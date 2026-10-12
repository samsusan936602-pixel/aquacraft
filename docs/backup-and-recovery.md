# AquaCraft backup and recovery

Backup date: 2026-10-12 (Asia/Shanghai).

Repository: https://github.com/samsusan936602-pixel/aquacraft (private).

The repository contains the editable Next.js source, product data, images,
scrapers, tests, and deployment configuration. The backup release also stores
the local static export, deployment archives, screenshots, and other local
artifacts. Dependency directories and Next.js build caches can be regenerated.
Credentials are excluded from both the repository and release assets.

## Restore and change through GitHub

```powershell
git clone https://github.com/samsusan936602-pixel/aquacraft.git E:\web\web20-work
cd E:\web\web20-work
npm ci
npm run dev
```

Commit and push changes, then run `npm run build` to generate `out/` and deploy
that export to the server. A GitHub push alone does not deploy the website;
no automatic deployment workflow is configured in this backup.

## Change on the server

The checked-in Nginx and Caddy configurations refer to `/var/www/carvontrade`
and the domains `carvontrade.com`, `www.carvontrade.com`, and
`scan.carvontrade.com`. These are configuration evidence, not a fresh inspection
of the running server.

This project uses `output: "export"`, unoptimized images, and asset prefix `/v2`.
The server may contain only exported HTML, JavaScript, CSS, and images.
Small changes to exported files are possible, but source changes require a
checkout on the server or another build machine and a new build. Preserve a
server backup before replacing files and preserve the `/v2/_next/` mapping.
Direct export edits should be reflected in source to survive future builds.

## Local credentials

After local cleanup, `.local-deploy/` retains recovery information and copies of
deployment configuration. Existing credentials under the user's `.ssh/`
directory remain in their original location. Do not commit local credentials
or copy them into a public web directory.
