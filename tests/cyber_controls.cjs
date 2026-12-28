// Exercise the exported game functions directly without a physical headset.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const html = require('node:fs').readFileSync('public/cyber-chess-2/index.html','utf8');
const start = html.indexOf('function readStick(');
const end = html.indexOf('const tableButtons=', start);
assert(start > 0 && end > start);
const units = html.match(/const foot = [^;]+;\s*const radius = [^;]+;/)[0];
const {consumePosture, stickStep, updateLook, boundedStep} =
  vm.runInNewContext(units + html.slice(start,end) +
    '\n({consumePosture, stickStep, updateLook, boundedStep})');
const near = (a,b) => assert.ok(Math.abs(a-b)<1e-7, a+' differs from '+b);
const pose = {8:0,9:0,10:1,13:1.22};
const controller = (handedness,axes=[0,0]) =>
  ({handedness,gamepad:{axes,buttons:Array.from({length:6},()=>({pressed:false,value:0}))}});
const step = (axes,keys=[]) => stickStep([controller('left',axes)],pose,.04,new Set(keys));
near(Math.hypot(...step([.1,0])),0);
near(step([0,0,0,-1])[1],-.054);
near(Math.hypot(...step([1,1])),.054);
for (const shift of ['ShiftLeft','ShiftRight']) near(step([0,0],['w',shift])[1],-.108);
near(boundedStep(0,.59,0,-.05)[1],.5772-.59);
for (const hand of ['left','right']) {
  const pad = controller(hand);
  const tick = nav => updateLook(nav,[pad],1/90,{x:0,y:0},pose[13]);
  for (const base of [0,1.65]) {
    pose[13] = base === 0 ? 1.22 : 0;
    const nav = {pitch:.2,yaw:0,height:base,baseHeight:base,down:0};
    const press = key => consumePosture(new Set(['pose-'+key]),nav,base,pose);
    press('z');
    near(nav.height,base+.4572);
    press('c');
    near(nav.height+pose[13],.0254);
    press('x');
    near(nav.height,base-.4572);
    near(nav.pitch,.2);
    pad.gamepad.buttons[5].pressed=true;
    tick(nav);
    near(nav.height,base+.43);
    tick(nav);
    near(nav.height,base+.43);
    pad.gamepad.buttons[5].pressed=false;
    tick(nav);
    press('c');
    pad.gamepad.buttons[5].value=.7;
    tick(nav);
    near(nav.height,base+.43);
    near(nav.pitch,.2);
    pad.gamepad.buttons[5].value=0;
    pad.gamepad.buttons[4].pressed=true;
    let peak=0;
    for(let i=0;i<120;i++){tick(nav);peak=Math.max(peak,nav.jumpOffset);}
    assert(peak>.91 && peak<=.9144);
    near(nav.jumpOffset,0);
    pad.gamepad.buttons[4].pressed=false;
  }
}
console.log('Movement, posture, controller stand and jump passed');

// A focus change can happen after mousemove but before the next XR frame.
for (const event of ['blur', 'visibilitychange']) {
  const handlers = {};
  const target = {addEventListener(name, fn) { handlers[name] = fn; }};
  const inputs = {
    window: target, document: {...target, hidden:false}, session:{visibilityState:'visible'},
    remote:{open:false}, twitchRemote:{open:false}, keys:new Set(), spaceJump:false,
    pointer:null, cancelPickup() { inputs.cancelled = true; }
  };
  const mouse = vm.runInNewContext(html.slice(html.indexOf("window.addEventListener('keydown'"),
    html.indexOf('let pointer;', html.indexOf('const vrMouse='))) + '\nvrMouse', inputs);
  const press = key => handlers.keydown({key, target:{}, preventDefault() {}});
  press('w');
  press(' ');
  handlers.mousemove({movementX:12, movementY:-8});
  assert(inputs.keys.has('w') && inputs.spaceJump);
  assert.deepEqual([mouse.x, mouse.y], [12, -8]);
  if (event === 'visibilitychange') inputs.document.hidden = true;
  handlers[event]();
  assert(inputs.cancelled && !inputs.spaceJump && !inputs.keys.size);
  assert.deepEqual([mouse.x, mouse.y], [0, 0], event);
  inputs.document.hidden = false;
  press('d');
  handlers.mousemove({movementX:3, movementY:1});
  assert(inputs.keys.has('d'));
  assert.deepEqual([mouse.x, mouse.y], [3, 1]);
}
console.log('Focus loss clears queued XR mouse, jump and movement input');
