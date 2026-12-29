// Run node tests/cyber_pieces.cjs from the repository root.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
const start = html.indexOf('const names =');
const end = html.indexOf('const canvas =', start);
assert(start >= 0 && end > start);
const {createGame, key} = vm.runInNewContext(
  html.slice(start, end) + '\n({createGame,key})', {clearTimeout, setTimeout});
const game = createGame(() => {});
let cases = 0;

// Run the game draw loops with a recorder in place of WebGL.
function section(first, after) {
  const from = html.indexOf(first), to = html.indexOf(after, from);
  assert(from >= 0 && to > from, first);
  return html.slice(from, to);
}
const lines = html.split("\n");
const geometry = ['foot','radius','spacing','world','boardY','kingBaseTotal',
  'kingBaseHeight','kingFigureHeight','sculptScale','carpetRadius'].map(name =>
  lines.find(line=>line.startsWith('const '+name+'=') ||
    line.startsWith('const '+name+' ='))
).join('\n');
const drawPieces = vm.runInNewContext(
  geometry + section('const floorSpacing=', 'function draw(p,v,') +
  '(function(held,carpetReady,drawBuffer,gl){\n' +
  section('const figures=[],floor=[];', 'let x,y,yaw,pitch,z,fieldOfView,overhead;') + ')',
  {game, session:true, displacement:1, floorScale:2, material:3, viewer:null, v:null,
   sculptureBuffer:piece=>({buffer:piece,count:1}), drawFigureArt() {}}
);
function checkMirror(held=null, ready=true) {
  let position, floor=false;
  const table=new Map(), carpet=new Map();
  drawPieces(held,ready,piece=>{
    const target=floor?carpet:table;
    assert(!target.has(piece),'duplicate piece');
    target.set(piece,position);
  },{
    uniform3f(_, ...xyz){ position=xyz; },
    uniform2f(_, scale){ floor=scale>0; },
    uniform1f(){}
  });
  assert.equal(table.size,game.pieces.size);
  assert.equal(carpet.size,ready?table.size:0);
  const near=(a,b)=>assert(Math.abs(a-b)<1e-7, a+' differs from '+b);
  for(const piece of game.pieces.values()){
    const [x,lift,z]=table.get(piece);
    const raised=held?.piece===piece;
    near(x,raised?held.x:(piece.x-7.5)*.756/16);
    near(z,raised?held.z:(piece.y-7.5)*.756/16);
    near(lift,raised?held.lift:0);
    if(!ready)continue;
    const [cx,cy,cz]=carpet.get(piece);
    const ratio=Math.sqrt(1000/Math.PI)*.3048*42/400/(.756/16);
    near(cx,x*ratio);
    near(cz,z*ratio);
    near(cy,.006+.0127+lift*.254/.075);
  }
}
game.reset(-1,0);
checkMirror(null,false);
checkMirror();

// Express positions from North, then rotate both the pieces and the expected moves.
for (let side = 0; side < 4; side++) {
  const opposite = (side + 2) % 4;
  function rotate([x,y]) {
    for (let i=0; i<side; i++) [x,y] = [15-y,x];
    return [x,y];
  }
  function check(label, type, from, to, legal, extras = [], result = type) {
    const context = label + ' from seat ' + side;
    game.reset(-1, side);
    const state = game.exportState();
    state.active = [side, opposite];
    const pieces = [[type,from,side], ['G',[10,15],opposite], ...extras];
    if (type !== 'G') pieces.push(['G',[7,0],side]);
    state.pieces = pieces.map(([type,point,owner = opposite]) => {
      const [x,y] = rotate(point);
      return [key(x,y), {type,x,y,side:owner}];
    });
    game.loadState(state);
    const before = JSON.stringify(game.exportState());
    const [x,y] = rotate(to);
    const piece = game.grabbable(...rotate(from));
    assert(piece, context);
    game.lift(piece);
    checkMirror({piece,x:.123,z:-.164,lift:.04});
    assert.equal(game.destinations.some(([a,b]) => a===x && b===y), legal, context);
    const captured = game.pieces.has(key(x,y));
    game.drop(piece,[x,y]);
    checkMirror();
    if (legal) {
      assert.equal(game.pieces.size, pieces.length - Number(captured), context);
      assert(!game.pieces.has(key(...rotate(from))), context);
      const moved = game.pieces.get(key(x,y));
      assert.equal(moved.type, result, context);
      assert.equal(moved.side, side, context);
      assert.equal(game.exportState().turn, opposite, context);
      game.takeBack();
      checkMirror();
    } else {
      assert(!game.undoReady, context);
      assert(!game.applyMove([...rotate(from),x,y]), context);
    }
    assert.equal(JSON.stringify(game.exportState()), before, context);
    cases++;
  }

  for (const [type,to,block] of [
    ['T',[7,10],[7,9]], ['B',[10,10],[8,8]],
    ['Q',[10,7],[8,7]], ['Q',[4,10],[6,8]]
  ]) {
    check(type+' capture',type,[7,7],to,true,[['P',to]]);
    check(type+' blocked',type,[7,7],to,false,[['P',block]]);
    check(type+' friendly target',type,[7,7],to,false,[['P',to,side]]);
  }
  check('knight jumps and captures','N',[7,7],[8,9],true,[['P',[7,8],side],['P',[8,9]]]);
  check('knight cannot slide','N',[7,7],[7,9],false);
  check('knight cannot land outside board','N',[4,4],[2,3],false);
  check('king captures','G',[7,7],[8,8],true,[['P',[8,8]]]);
  check('king cannot enter check','G',[7,7],[8,7],false,[['T',[8,11]]]);
  check('pinned rook','T',[7,3],[8,3],false,[['T',[7,9]]]);
  check('remove pin','T',[7,3],[7,9],true,[['T',[7,9]]]);
  check('opening double step','P',[6,1],[6,3],true);
  check('blocked double step','P',[6,1],[6,3],false,[['P',[6,2]]]);
  check('wing capture','P',[6,1],[5,2],true,[['P',[5,2]]]);
  check('center sideways','P',[6,4],[5,4],true);
  check('center diagonal','P',[6,4],[5,5],false,[['P',[5,5]]]);
  check('empty return home','P',[6,4],[6,3],false);
  check('capture back home','P',[6,4],[6,3],true,[['P',[6,3]]]);
  check('promotion','P',[6,14],[6,15],true,[],'Q');
}
console.log(cases, 'piece movement, capture, undo and carpet mirror cases passed');
