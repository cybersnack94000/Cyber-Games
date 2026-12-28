// Run from the repository root with node tests/cyber_trigger.cjs.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
function section(start, end) {
  const i = html.indexOf(start), j = html.indexOf(end, i);
  assert(i >= 0 && j > i, start);
  return html.slice(i, j);
}

// Supply tracked poses to the actual WebXR event handlers.
for (const handedness of ['left','right']) {
  const source = {handedness,targetRaySpace:{}}, handlers = {};
  const active = {visibilityState:'visible', addEventListener(name, fn) {handlers[name]=fn;}};
  let exits=0;
  const {game, world, aim} = vm.runInNewContext(
    section('const names =','const canvas =') +
    section('const spacing=.756','const boardColors=') +
    section('function tableIntersection(', 'function axes(') +
    section('function gripPoint(', 'function indexLeft(') +
    section('const tableButtons=', 'function pointerMesh(') +
    section('function rayHit(m)', 'let press=null;') +
    'const game=createGame(()=>{}); let held=null, overhead=false, previousTime, spaceJump;\n' +
    section('let press=null;', 'keys.clear();spaceJump=false;pointer=null;') +
    '({game, world, aim})', {
      active, AbortController, clearTimeout, setTimeout, keys:new Set(), vrMouse:{},
      start:{}, voice:null, updatePieces(){}, exitVR(){exits++;}
    });
  // Native target points straight down. Grip tracking may be unavailable.
  function frameAt([x,z], grip=null) {
    const matrix = new Float32Array([1,0,0,0, 0,0,-1,0, 0,1,0,0, x,1.3,z,1]);
    return {getPose(space) {
      const pose = space===source.targetRaySpace ? matrix : grip;
      return pose && {transform:{matrix:pose}};
    }};
  }
  function fire(name, square, inputSource=source) {
    const frame = square ? frameAt(square.map(world)) : {getPose:()=>null};
    handlers[name]({inputSource, frame});
  }
  const native = frameAt([0,0]);
  assert.equal(aim(native,source)[9],1,'preserve native ray without grip space');
  source.gripSpace={};
  assert.equal(aim(native,source)[9],1,'preserve native ray during grip tracking loss');
  const grip = new Float32Array([1,0,0,0, 0,1,0,0, 0,0,1,0, 0,1.3,0,1]);
  assert(Math.abs(aim(frameAt([0,0],grip),source)[9]-Math.sin(70*Math.PI/180))<1e-6);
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
  const action = z => handlers.selectstart({inputSource:source,frame:frameAt([.32,z])});
  action(.335);
  assert.equal(game.history.length,0);
  assert.equal(game.describe(...pawn),'South Pawn');
  assert.equal(exits,0);
  action(.305);
  assert.equal(exits,1);
  console.log(handedness,'trigger tap, drag, cancellation and recovery passed');
}
