import { lancer } from './navigateur.mjs';
const b = await lancer(); const p = await (await b.newContext({ viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true })).newPage();
const errs = []; p.on('pageerror', e => errs.push(String(e.stack || e).slice(0, 600))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 300)); });
await p.goto('file://' + process.cwd() + '/dist/index.html#test');
await p.waitForFunction(() => window.__game, null, { timeout: 90000 }).then(() => console.log('jeu prêt'), () => console.log('pas prêt'));
console.log(errs.slice(0, 3).join('\n')); await b.close();
