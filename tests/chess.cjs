// Run from the repository root with node tests/chess.cjs
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new vm.Script(script);
const start = script.indexOf('const names =');
const end = script.indexOf('const canvas =');
assert(start >= 0 && end > start);
const createGame = vm.runInNewContext(script.slice(start, end) + '\ncreateGame', {
  clearTimeout, setTimeout() { // Bots are advanced synchronously below.
    return undefined;
  }
});
function snapshot(game) {
  const state = game.exportState();
  state.pieces.sort(([a], [b]) => a - b);
  return JSON.stringify(state);
}
for (const solo of [false, true]) {
  const game = createGame(() => {}, true);
  game.reset(2, 2, 1, solo ? [0, 1, 3] : []);
  const original = snapshot(game);
  assert.equal(game.pieces.size, 64);
  assert.equal(game.applyMove([8,1,8,2]), false);
  assert.equal(game.applyMove([8,14,9,13]), false);
  const pawn = game.grabbable(8,14);
  game.lift(pawn);
  assert(game.destinations.some(([x,y]) => x === 8 && y === 13));
  game.drop(pawn,[8,13]);
  assert.equal(game.describe(8,13), 'South Pawn');
  assert.match(game.message,/West to move/);
  game.playBots();
  assert.equal(game.history.length, solo ? 4 : 1);
  if (solo) assert.match(game.message,/South to move/);
  game.takeBack();
  assert.equal(snapshot(game),original);
  console.log(solo ? 'Solo + three bots passed' : 'Local play passed');
}
