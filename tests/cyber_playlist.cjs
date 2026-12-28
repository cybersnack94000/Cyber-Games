// Run with node tests/cyber_playlist.cjs from the repository root.
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
function check(ok, message) {
  if (!ok) throw Error(message);
}
const start = html.indexOf("const picker=tvEl('fileTV')");
const end = html.indexOf('const tvTexture=', start);
check(start >= 0 && end > start, 'Missing local TV handlers');

const pending = [];
const player = {
  setAttribute() {}, pause() {}, load() {}, removeAttribute() {},
  play() {
    return new Promise((resolve, reject) => pending.push({resolve, reject}));
  }
};
const controls = {trackTV: {add() {}, replaceChildren() {}}};
const tvEl = id => controls[id] ??= {};
const note = {};
let serial = 0;
vm.runInNewContext(html.slice(start,end), {
  tvEl, note, document: {createElement: () => player},
  URL: {createObjectURL: () => 'blob:test-' + ++serial, revokeObjectURL() {}},
  screenTV: {replaceChildren() {}}, remote: {close() {}}, external: {}, standby: {},
  Option: function() {}, uploadTV() {}
});

async function test() {
  controls.fileTV.files = [{name:'first.webm'}, {name:'second.webm'}];
  controls.fileTV.onchange();
  const blocked = {name:'NotAllowedError'};
  // Replay the first file after switching away. Both the player and index match again.
  for (const index of [1,0]) {
    controls.trackTV.selectedIndex = index;
    controls.replayTV.onclick();
  }
  check(pending.length === 3, 'Expected three playback attempts');
  pending[2].resolve();
  pending[0].reject(blocked);
  await Promise.resolve();
  check(note.textContent === '', 'Old playback failure interrupted successful replay');
  controls.replayTV.onclick();
  pending[3].reject(blocked);
  await Promise.resolve();
  check(note.textContent.includes('Press Play'), 'Current autoplay warning missing');
  controls.clearTV.onclick();
  pending[1].reject(blocked);
  await Promise.resolve();
  check(note.textContent === '', 'Old playback warning appeared after clearing');
}
test().then(() => console.log('Playlist playback warning checks passed'));
