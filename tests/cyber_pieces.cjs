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
    assert.equal(game.destinations.some(([a,b]) => a===x && b===y), legal, context);
    const captured = game.pieces.has(key(x,y));
    game.drop(piece,[x,y]);
    if (legal) {
      assert.equal(game.pieces.size, pieces.length - Number(captured), context);
      assert(!game.pieces.has(key(...rotate(from))), context);
      const moved = game.pieces.get(key(x,y));
      assert.equal(moved.type, result, context);
      assert.equal(moved.side, side, context);
      assert.equal(game.exportState().turn, opposite, context);
      game.takeBack();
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
console.log(cases, 'piece movement, capture and undo cases passed');
