// Verify the secondary render pass without a headset or media connection.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html','utf8');
function section(start,end){
  const a=html.indexOf(start), b=html.indexOf(end,a);
  assert(a>=0 && b>a);
  return html.slice(a,b);
}
const button={}, screenTV={}, twitchScreen={};
let draws=0, binds=0;
const gl={
  bindFramebuffer(){binds++;}, viewport(){}, clear(){}
};
const {updateSeatView, setTVVisibility} = vm.runInNewContext(
  section('let tvsHidden=',"tvEl('toggleTVs').onclick") +
  'let seatMode=true, lastSeatFrame=-Infinity; const seatTarget={};' +
  section('function updateSeatView(', 'function disableSeat(') +
  '({updateSeatView,setTVVisibility})', {
    screenTV, twitchScreen, gl, tvEl:()=>button,
    draw(projection,view,seat){assert.equal(seat,true); draws++;}
  });
for(const time of [0,1000]){
  updateSeatView(time);
  const before = draws, priorBinds = binds;
  assert(before>0);
  setTVVisibility(true);
  assert(screenTV.hidden && twitchScreen.hidden);
  updateSeatView(time+100);
  assert.equal(draws,before,'hidden TVs must skip the secondary camera');
  assert.equal(binds,priorBinds);
  setTVVisibility(false);
  updateSeatView(time+101);
  assert.equal(draws,before+1);
  updateSeatView(time+110);
  assert.equal(draws,before+1,'preserve camera rate limit');
}
console.log('Hidden camera pause and resume passed twice');

// Run the desktop and headset per-frame paths with active video sources.
const desktop = section('if(seatMode)twitchScreen.hidden', 'else placeTV(');
const headset = section('gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);\n      if', 'for(const eye of pose.views)');
for (const [mode,code] of [['desktop',desktop],['headset',headset]]) {
  const uploads=[];
  const tick=vm.runInNewContext(
    section('let tvsHidden=',"tvEl('toggleTVs').onclick") +
    '(hidden)=>{ setTVVisibility(hidden); '+code+'}', {
      gl, screenTV, twitchScreen, tvEl:()=>button, seatMode:false,
      twitchFeed:{srcObject:{}}, localURL:'blob:test',
      uploadTwitch(){uploads.push('shared');},uploadTV(){uploads.push('local');}
    });
  tick(true);
  assert.deepEqual(uploads,[],mode+' uploaded hidden video');
  tick(false);
  assert.deepEqual(uploads,mode==='desktop'?['shared']:['local','shared']);
}
console.log('Desktop and headset video upload gating passed');
