const fs = require('node:fs');
const assert = require('node:assert/strict');
const h = fs.readFileSync('frontend/public/arena-v2/index.html','utf8');
for (const theme of ['dark','light','cyber','solar','contrast','auto','custom']) assert(h.includes(`value="${theme}"`));
for (const id of ['editor','file','hash','providers-body','worker-state']) assert(h.includes(`id="${id}"`));
console.log('Static UI contract PASS; not a browser functional test');
