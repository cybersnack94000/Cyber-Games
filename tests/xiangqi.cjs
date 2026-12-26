// Validate the original 27x27 Index VR rules independently of WebGL.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('archive/cyber-chess-vr/Cyber-Chess-Index-VR.html', 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new vm.Script(script);
const rules = script.slice(script.indexOf('const names ='), script.indexOf('const canvas ='));
const create = vm.runInNewContext(rules + '\ncreateGame', {clearTimeout});
const moves = [[13,4,13,5], [22,13,21,13], [13,22,13,21], [4,13,5,13]];
for (const direction of [-1, 1]) {
  for (let first = 0; first < 4; first++) {
    const game = create(() => {}, false);
    game.reset(-1, first, direction, []);
    const snapshot = () => JSON.stringify([...game.pieces].sort(([a], [b]) => a-b));
    const before = snapshot();
    assert.equal(game.pieces.size, 88);
    assert.equal(game.applyMove(moves[(first+1)%4]), false);
    for (let i = 0; i < 4; i++) {
      const move = moves[(first + direction*i + 4)%4];
      assert.equal(game.undoReady, false);
      assert.equal(game.applyMove(move), true);
    }
    assert.equal(game.undoReady, true);
    game.takeBack();
    assert.equal(snapshot(), before);
    assert.equal(game.exportState().turn, first);
    assert.equal(game.exportState().history.length, 0);
  }
}
console.log('All eight opening seat and direction combinations passed');
