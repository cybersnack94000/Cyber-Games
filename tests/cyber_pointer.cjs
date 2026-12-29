// Run from the repository root with node tests/cyber_pointer.cjs.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
function section(start, end) {
  const i = html.indexOf(start), j = html.indexOf(end, i);
  assert(i >= 0 && j > i, start);
  return html.slice(i, j);
}

const handlers = {};
let focused;
const events = {
  addEventListener(name, fn) {handlers[name]=fn;},
  setPointerCapture() {}
};
const {game, world, view} = vm.runInNewContext(
  section('const names =','const canvas =') +
  section('const spacing=.756','const boardColors=') +
  section('function boardPoint(', 'function axes(') +
  'const game=createGame(()=>{}); let held=null, pointer, session=null, overhead=true, boardZoom=1;\n' +
  section("window.addEventListener('keydown',e=>{","window.addEventListener('keyup'") +
  section("roomInput.addEventListener('pointerdown'", "roomInput.addEventListener('contextmenu'") +
  'let yaw=0,pitch=0; const view={room(){overhead=false},board(){overhead=true},angles(){return [yaw,pitch]}}; ({game, world, view})', {
    window:events, roomInput:events, clearTimeout, setTimeout,
    mouseIntersection:e=>e.hit, updatePieces(){}, focusPoint(x,y){ focused=[x,y]; }
  });

for (const pointerType of ['mouse','touch']) {
  function send(name, row=14, pointerId=1) {
    handlers[name]({pointerId,pointerType,button:0,clientX:100,clientY:30*row,hit:[8,row].map(world)});
  }
  game.reset(-1,2);
  send('pointerdown');
  assert(game.selected);
  handlers.keydown({key:'Escape',target:{}});
  assert.equal(game.selected,null);
  send('pointerup');
  assert.equal(game.selected,null,'release after Escape must not reselect');
  for (const cancel of ['pointercancel','lostpointercapture']) {
    send('pointerdown');
    send('pointermove',13);
    send(cancel);
    send('pointerup',13);
    assert.equal(game.selected,null);
    assert.equal(game.history.length,0);
  }
  // Moving the same pointer after Escape must not rotate the room.
  view.room();
  send('pointerdown');
  const angles=view.angles();
  handlers.keydown({key:'Escape',target:{}});
  handlers.pointermove({pointerId:1,clientX:125,clientY:420,movementX:25,movementY:0});
  assert.deepEqual(view.angles(),angles,'cancelled drag rotated the camera');
  send('pointerup',13);
  view.board();
  focused=null;
  send('pointerdown');
  send('pointerup',10);
  assert.equal(focused,null,'illegal drop changed keyboard focus');
  assert.equal(game.history.length,0);
  // A fast drag can arrive without an intermediate move event.
  send('pointerdown');
  send('pointerup',13,2);
  assert.equal(game.history.length,0);
  send('pointerup',13);
  assert.equal(game.describe(8,13),'South Pawn');
  assert.deepEqual(focused,[8,13],'drag left the keyboard cursor behind');
  game.takeBack();
  send('pointerdown');
  send('pointerup');
  // Adjacent squares can be less than the four-pixel drag threshold apart
  // when a tap starts right beside the grid line.
  const edge=(world(12)+world(13))/2;
  for (const [name,offset] of [['pointerdown',-1],['pointerup',1]]) {
    handlers[name]({pointerId:1,pointerType,button:0,clientX:100,clientY:375+offset,
                    hit:[world(8),edge+offset*.001]});
  }
  assert.equal(game.history.length,0,'a short tap across a grid line committed a move');
  assert.equal(game.selected,game.grabbable(8,14),'crossing the line cleared selection');
  send('pointerdown',12);
  send('pointerup',13);
  assert.equal(game.history.length,0,'drifting between destinations must cancel the tap');
  send('pointerdown',13);
  send('pointerup',13);
  assert.equal(game.describe(8,13),'South Pawn');
  console.log(pointerType,'cancel, drag and tap passed');
}
