const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');

// Start next start using pre-built .next
const server = spawn('node', ['node_modules/next/dist/bin/next', 'start', '-p', '3005'], {
  cwd: 'E:\\web\\web20',
  stdio: 'pipe',
  shell: true
});

server.stdout.on('data', (d) => process.stdout.write('SRV: ' + d.toString()));
server.stderr.on('data', (d) => process.stderr.write('ERR: ' + d.toString()));

function waitForServer(cb, attempts) {
  attempts = attempts || 0;
  if (attempts > 30) { console.log('Server failed to start'); process.exit(1); }
  http.get('http://localhost:3005', (res) => { res.resume(); cb(); }).on('error', () => setTimeout(() => waitForServer(cb, attempts+1), 1000));
}

waitForServer(async () => {
  console.log('Server ready, launching puppeteer...');
  const puppeteer = require('puppeteer');
  const browser = await puppeteer.launch({ headless: 'new', args: ['--no-sandbox','--disable-setuid-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });
  
  const pages = [
    { url: 'http://localhost:3005/', name: 'home' },
    { url: 'http://localhost:3005/shop', name: 'shop' },
    { url: 'http://localhost:3005/shop/precision-tools', name: 'category' },
    { url: 'http://localhost:3005/shop/professional-single-edge-nipper', name: 'product' },
    { url: 'http://localhost:3005/bundles', name: 'bundles' },
    { url: 'http://localhost:3005/cart', name: 'cart' },
    { url: 'http://localhost:3005/checkout', name: 'checkout' },
    { url: 'http://localhost:3005/account/login', name: 'login' },
    { url: 'http://localhost:3005/about', name: 'about' },
    { url: 'http://localhost:3005/policies/returns', name: 'returns' },
    { url: 'http://localhost:3005/faq', name: 'faq' },
    { url: 'http://localhost:3005/learn', name: 'learn' },
  ];

  fs.mkdirSync('screenshots', { recursive: true });
  
  for (const pg of pages) {
    try {
      await page.goto(pg.url, { waitUntil: 'networkidle0', timeout: 30000 });
      await new Promise(r => setTimeout(r, 2000));
      await page.screenshot({ path: 'screenshots/' + pg.name + '.png' });
      console.log('OK: ' + pg.name);
    } catch(e) {
      console.log('FAIL: ' + pg.name + ' - ' + e.message);
    }
  }

  // Homepage scroll screenshot
  try {
    await page.goto('http://localhost:3005/', { waitUntil: 'networkidle0', timeout: 30000 });
    await new Promise(r => setTimeout(r, 2000));
    await page.evaluate(() => window.scrollTo(0, 900));
    await new Promise(r => setTimeout(r, 1500));
    await page.screenshot({ path: 'screenshots/home-categories.png' });
    console.log('OK: home-categories');
  } catch(e) { console.log('FAIL: home-scroll'); }

  await browser.close();
  console.log('All screenshots done');
  server.kill();
  process.exit(0);
});
