// Run with node tests/cyber_multiplayer.cjs from the repository root.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html', 'utf8');
function section(start, end) {
  const i = html.indexOf(start), j = html.indexOf(end, i);
  assert(i >= 0 && j > i, start);
  return html.slice(i, j);
}

// Exercise the actual menu mapping and engine with a manually advanced clock.
const timers = new Set();
const controls = {players:{}, seat:{}, first:{}, direction:{}};
const {game, resetLocal} = vm.runInNewContext(
  section('const names =', 'const canvas =') +
  'const game = createGame(() => {}); let cursor, boardHelp;\n' +
  section('function resetLocal(', "document.querySelector('#new-game').onclick") +
  '({game, resetLocal})', {
    ...controls, cancelPickup() {},
    setTimeout(fn) { const timer = {fn}; timers.add(timer); return timer; },
    clearTimeout(timer) { timers.delete(timer); }
  });

function advanceBots(turn, humans, dir) {
  for (let n = 0; !humans.includes(turn); n++) {
    assert(n < 3);
    assert.equal(timers.size, 1);
    const [timer] = timers;
    timers.delete(timer);
    const before = game.history.length;
    timer.fn();
    assert.equal(game.history.length, before + 1);
    turn = (turn + dir + 4) % 4;
  }
  assert.equal(timers.size, 0);
  assert.equal(game.exportState().turn, turn);
  return turn;
}

function move(turn) {
  const pawn = [...game.pieces.values()].find(p => p.side === turn && p.type === 'P');
  assert.equal(game.grabbable(pawn.x, pawn.y), pawn);
  game.lift(pawn);
  assert(game.destinations.length);
  game.drop(pawn, game.destinations[0]);
  assert(game.undoReady);
}

const seats = [0,1,2,3];
const modes = [['local2',[0,2]], ['local3',[0,1,2]], ['local',seats],
  ...seats.map(i => ['solo',[i]])];
let cases = 0;
for (const [mode, humans] of modes) for (const dir of [1,-1]) for (const first of seats) {
  controls.players.value = mode;
  controls.seat.value = String(humans[0]);
  controls.direction.value = String(dir);
  controls.first.value = String(first);
  resetLocal();
  assert.deepEqual([...game.exportState().bots], seats.filter(i => !humans.includes(i)));
  const turn = advanceBots(first, humans, dir);
  assert(!game.undoReady);
  const original = JSON.stringify(game.exportState());
  const next = (turn + dir + 4) % 4;
  move(turn);
  assert.equal(timers.size, Number(!humans.includes(next)));
  game.takeBack();
  assert.equal(timers.size, 0);
  assert.equal(JSON.stringify(game.exportState()), original);
  move(turn);
  advanceBots(next, humans, dir);
  game.takeBack();
  assert.equal(JSON.stringify(game.exportState()), original);
  assert(!game.undoReady);
  move(turn);
  resetLocal();
  assert.equal(game.history.length, 0);
  assert(!game.undoReady);
  assert.equal(timers.size, Number(!humans.includes(first)));
  cases++;
}
console.log(cases, 'seat, starter and direction combinations passed');
