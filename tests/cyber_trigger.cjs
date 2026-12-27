// Run from the repository root with node tests/cyber_trigger.cjs.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
function section(start, end) {
  const i = html.indexOf(start), j = html.indexOf(end, i);
  assert(i >= 0 && j > i, start);
  return html.slice(i, j);
}

// Supply synthetic ray intersections to the actual WebXR event handlers.
for (const handedness of ['left','right']) {
  const source = {handedness}, handlers = {};
  const active = {visibilityState:'visible', addEventListener(name, fn) {handlers[name]=fn;}};
  const {game, world} = vm.runInNewContext(
    section('const names =','const canvas =') +
    section('const spacing=.756','const boardColors=') +
    section('function boardPoint(', 'function axes(') +
    'const game=createGame(()=>{}); let held=null, overhead=false, previousTime, spaceJump;\n' +
    section('let press=null;', 'keys.clear();spaceJump=false;pointer=null;') +
    '({game, world})', {
      active, clearTimeout, setTimeout, keys:new Set(), vrMouse:{},
      aim:frame=>frame, rayHit:hit=>hit, tableAction:()=>-1, updatePieces(){}
    });
  function fire(name, square, inputSource=source) {
    handlers[name]({inputSource, frame:square && square.map(world)});
  }
  const down = square => fire('selectstart', square);
  const up = square => fire('selectend', square);
  const tap = square => {down(square); up(square);};
  const pawn=[8,14], target=[8,13];
  game.reset(-1,2);
  tap(pawn);
  const selected = game.selected;
  assert(selected);
  down(target);
  up([9,13]);
  assert.equal(game.history.length,0,'drifting to another square must cancel a destination tap');
  assert.equal(game.selected,selected);
  down(target);
  up(null);
  assert.equal(game.history.length,0);
  tap(target);
  assert.equal(game.describe(...target),'South Pawn');
  game.takeBack();
  down(pawn);
  fire('selectend',target,{});
  assert.equal(game.history.length,0);
  up(target);
  assert.equal(game.describe(...target),'South Pawn');
  game.takeBack();
  down(pawn);
  handlers.inputsourceschange({removed:[source]});
  up(target);
  assert.equal(game.selected,null);
  assert.equal(game.history.length,0);
  down(pawn);
  active.visibilityState='visible-blurred';
  handlers.visibilitychange();
  up(target);
  tap(pawn);
  assert.equal(game.selected,null,'ignore controller input while the system overlay is open');
  active.visibilityState='visible';
  handlers.visibilitychange();
  down(pawn);
  up(target);
  assert.equal(game.history.length,1);
  console.log(handedness,'trigger tap, drag, cancellation and recovery passed');
}
