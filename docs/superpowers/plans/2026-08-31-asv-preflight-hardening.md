# ASV Preflight Hardening Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the real, DNS-only `scan.carvontrade.com` origin suitable for a new external ASV scan without claiming PCI compliance.

**Architecture:** The scan host is a separate Nginx virtual host serving the same static Next.js export as the production site. Cloudflare keeps the scan A record DNS-only while the public site stays proxied. Changes are made only after a timestamped backup on the origin and are verified from an external network.

**Tech Stack:** Alibaba Cloud Linux 3, system Nginx, static Next.js export, Let’s Encrypt, Cloudflare DNS.

---

### Task 1: Record the actual origin and public baseline

**Files:**
- Read: `/etc/nginx/nginx.conf`, `/etc/nginx/conf.d/*.conf`, `/etc/os-release`
- Read: Cloudflare DNS records for `scan.carvontrade.com` and `carvontrade.com`
- Output: `/root/asv-preflight-<UTC timestamp>/baseline.txt` on the origin

- [ ] **Step 1: Record OS, process, package, listener, and firewall state without changing it.**

```bash
date -u
hostname
uname -a
cat /etc/os-release
nginx -v
nginx -V
systemctl status nginx --no-pager
ps aux | grep -Ei '[n]ginx|[n]ode|[a]pache|[c]addy|[d]ocker'
ss -lntp
firewall-cmd --list-all || true
nft list ruleset || true
iptables -S || true
rpm -q nginx openssl openssh-server
dnf check-update nginx openssl openssh-server || true
```

- [ ] **Step 2: Confirm public reachability from outside the host.**

```powershell
Resolve-DnsName scan.carvontrade.com. -Type A -Server 1.1.1.1 -DnsOnly
Resolve-DnsName scan.carvontrade.com. -Type AAAA -Server 1.1.1.1 -DnsOnly
curl.exe --noproxy '*' -sSI http://scan.carvontrade.com/
curl.exe --noproxy '*' -sSI https://scan.carvontrade.com/
```

Expected: scan A resolves to the intended origin, no unexpected AAAA record exists, HTTP redirects to HTTPS, and HTTPS returns from Nginx.

### Task 2: Back up and harden the scan Nginx vhost

**Files:**
- Modify: `/etc/nginx/conf.d/scan-carvontrade.conf`
- Backup: `/root/asv-preflight-<UTC timestamp>/etc-nginx.tar.gz`
- Mirror: `E:\web\web20\deploy\nginx-scan-carvontrade.conf`

- [ ] **Step 1: Back up the live Nginx directory and record its checksum.**

```bash
backup_dir="/root/asv-preflight-$(date -u +%Y%m%dT%H%M%SZ)"
install -d -m 0700 "$backup_dir"
tar -czf "$backup_dir/etc-nginx.tar.gz" /etc/nginx
sha256sum "$backup_dir/etc-nginx.tar.gz" > "$backup_dir/etc-nginx.tar.gz.sha256"
```

- [ ] **Step 2: Apply only evidence-based hardening.**

Keep `ssl_protocols TLSv1.2 TLSv1.3;`, add `server_tokens off;`, and return `410` only for the explicitly verified nonexistent legacy paths `/member.php`, `/newreply.php`, and `/editpost.php`. Do not add a wildcard PHP block.

- [ ] **Step 3: Validate before reload and retain the backup for rollback.**

```bash
nginx -t
systemctl reload nginx
systemctl is-active nginx
```

Expected: all commands succeed; otherwise restore the saved `etc-nginx.tar.gz`, run `nginx -t`, and reload.

### Task 3: Upgrade externally exposed packages only when the installed build is behind supported security updates

**Files:**
- Backup: `/root/asv-preflight-<UTC timestamp>/rpm-packages.txt`
- Modify: supported system package database and Nginx binary only if an update is available

- [ ] **Step 1: Capture current package NEVRAs and available updates.**

```bash
rpm -qa | grep -E '^(nginx|openssl|openssh-server)-' | sort
dnf check-update nginx openssl openssh-server || true
```

- [ ] **Step 2: If a supported update is listed, update only those packages.**

```bash
dnf update -y nginx openssl openssh-server
nginx -t
systemctl restart nginx
systemctl is-active nginx
nginx -v
```

Expected: the package manager exits successfully, Nginx is active, and the live configuration passes. Do not replace a distribution package with an unrelated repository without reviewing all dependent vhosts.

### Task 4: Verify public exposure and TLS behavior

**Files:**
- Read: live `scan.carvontrade.com`

- [ ] **Step 1: Verify only the audit web ports are reachable from the external test network.**

```powershell
Test-NetConnection 47.90.168.51 -Port 80 -InformationLevel Quiet
Test-NetConnection 47.90.168.51 -Port 443 -InformationLevel Quiet
Test-NetConnection 47.90.168.51 -Port 3000 -InformationLevel Quiet
Test-NetConnection 47.90.168.51 -Port 3389 -InformationLevel Quiet
```

- [ ] **Step 2: Verify TLS protocol acceptance and precise legacy-path responses.**

```bash
openssl s_client -connect scan.carvontrade.com:443 -servername scan.carvontrade.com -tls1
openssl s_client -connect scan.carvontrade.com:443 -servername scan.carvontrade.com -tls1_1
openssl s_client -connect scan.carvontrade.com:443 -servername scan.carvontrade.com -tls1_2
openssl s_client -connect scan.carvontrade.com:443 -servername scan.carvontrade.com -tls1_3
```

Expected: TLS 1.0 and 1.1 fail; TLS 1.2 and 1.3 succeed. The three exact legacy paths return 410, while normal static pages and assets remain 200.

### Task 5: Leave management-channel and ASV workflow items explicit

**Files:**
- Read: Alibaba Cloud security group rules and ASV portal report/attestation workflow

- [ ] **Step 1: Do not close SSH until an independent management channel is verified.**

Restrict port 22 in the Alibaba Cloud security group to the user’s fixed administration IP or a verified cloud Workbench CIDR. Do not rely solely on the server firewall when the cloud security group is broad.

- [ ] **Step 2: Submit a new scan only after the remediation evidence is recorded.**

Use `https://scan.carvontrade.com` as the scan target. Scope Cloudflare email-routing MX records according to their real mail-routing role; do not delete them. Obtain an actual ASV PDF/CSV and complete any Scope Validation, Special Notes, dispute, final approval, and AoSC workflow required by the scanning platform.
