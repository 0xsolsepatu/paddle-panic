#!/usr/bin/env node
// Capture real gameplay frames from paddle-panic.html via CDP.
// No dependencies: uses Node's built-in WebSocket + fetch.
// Usage: node capture.js [seconds] [fps]
const { execFile, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const CHROME = process.env.HOME + '/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const GAME = 'file://' + path.resolve(__dirname, 'paddle-panic.html') + '?demo=1';
const SECONDS = parseFloat(process.argv[2] || '13');
const FPS = parseFloat(process.argv[3] || '10');
const OUT = path.resolve(__dirname, 'gameplay');
fs.mkdirSync(OUT, { recursive: true });

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function getTargets() {
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch('http://127.0.0.1:9222/json/list');
      const list = await res.json();
      const page = list.find(t => t.type === 'page');
      if (page) return page;
    } catch (e) { /* not up yet */ }
    await sleep(250);
  }
  throw new Error('devtools not reachable');
}

(async () => {
  const chrome = spawn(CHROME, [
    '--headless', '--disable-gpu', '--no-sandbox',
    '--remote-debugging-port=9222',
    '--window-size=1080,1920',
    '--hide-scrollbars',
    'about:blank',
  ], { stdio: 'ignore' });

  let ws;
  try {
    const target = await getTargets();
    ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    let id = 0;
    const pending = new Map();
    ws.onmessage = ev => {
      const m = JSON.parse(ev.data);
      if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    };
    const send = (method, params = {}) => new Promise(res => {
      const mid = ++id;
      pending.set(mid, res);
      ws.send(JSON.stringify({ id: mid, method, params }));
    });

    await send('Page.enable');
    await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: true });
    await send('Page.navigate', { url: GAME });
    await sleep(2000); // let the game start and the ball move

    // sanity: check for JS errors / game state
    const evalRes = await send('Runtime.evaluate', { expression: 'typeof state + "|" + score + "|" + bricks.filter(b=>b.alive).length', returnByValue: true });
    console.log('game state probe:', JSON.stringify(evalRes.result && evalRes.result.result && evalRes.result.result.value));

    const total = Math.round(SECONDS * FPS);
    const interval = 1000 / FPS;
    for (let i = 0; i < total; i++) {
      const t0 = Date.now();
      const shot = await send('Page.captureScreenshot', { format: 'png' });
      const data = shot.result && shot.result.data;
      if (!data) { console.log('frame', i, 'NO DATA', JSON.stringify(shot).slice(0, 200)); continue; }
      fs.writeFileSync(path.join(OUT, `frame-${String(i).padStart(3, '0')}.png`), Buffer.from(data, 'base64'));
      if (i % 20 === 0) console.log('frame', i, '/', total);
      const dt = Date.now() - t0;
      if (dt < interval) await sleep(interval - dt);
    }
    const endProbe = await send('Runtime.evaluate', { expression: 'state + "|" + score + "|" + speed.toFixed(2) + "|" + Math.round(paddleW)', returnByValue: true });
    console.log('end probe:', JSON.stringify(endProbe.result && endProbe.result.result && endProbe.result.result.value));
    console.log('DONE', total, 'frames in', OUT);
  } finally {
    if (ws) ws.close();
    chrome.kill('SIGKILL');
  }
})().catch(e => { console.error('FATAL', e); process.exit(1); });
