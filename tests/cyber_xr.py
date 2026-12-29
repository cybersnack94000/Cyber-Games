"""Simulate two headset sessions with real Chromium WebGL and synthetic XR poses."""
from base64 import b64encode
from pathlib import Path
from subprocess import check_output
from shutil import which
from playwright.sync_api import sync_playwright

html = Path("public/cyber-chess-2/index.html").read_text()
marker = "function drawBuffer(buffer,count,firstVertex=0){"
assert html.count(marker) == 1
html = html.replace(marker, marker + """
  if (buffer === tableBuffer) window.tableDraws++;
  if (buffer === tvMesh || buffer === twitchMesh) window.tvDraws++;
""")

upload = "gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,surface);"
assert html.count(upload) == 1
html = html.replace(upload, upload + "window.tvPixel=ctx.getImageData(640,360,1,1).data;")

shared_upload = upload.replace("surface", "twitchCanvas")
assert html.count(shared_upload) == 1
html = html.replace(shared_upload, shared_upload + "window.sharedPixel=ctx.getImageData(640,360,1,1).data;")

# Sample actual WebGL state only on the frames under test.
piece_draw = "drawBuffer(entry.buffer,entry.count);"
assert html.count(piece_draw) == 2
html = html.replace(piece_draw, piece_draw + """
    if(window.piecePass){
      const program=gl.getParameter(gl.CURRENT_PROGRAM);
      window.piecePass.push({
        piece, eye:gl.getParameter(gl.VIEWPORT)[0],
        buffer:gl.getParameter(gl.ARRAY_BUFFER_BINDING),
        scale:gl.getUniform(program,floorScale),
        pos:gl.getUniform(program,displacement)
      });
    }
""")
html = html.replace("carpetReady=true;", "carpetReady=window.carpetLoaded=true;")

mock = """
window.tvDraws = 0;
window.revoked = new Set();
const revoke = URL.revokeObjectURL.bind(URL);
URL.revokeObjectURL = url => { revoke(url); window.revoked.add(url); };
WebGLRenderingContext.prototype.makeXRCompatible = async () => {};
window.XRWebGLLayer = class {
  framebuffer = null;
  getViewport(eye) { return {x:eye.x,y:0,width:120,height:120}; }
};
const identity = new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]);
window.XRRigidTransform = class {
  constructor(position) {
    this.matrix = identity.slice();
    this.inverse = {position};
  }
};
class Session extends EventTarget {
  visibilityState = 'visible';
  inputSources = [];
  updateRenderState() {}
  requestAnimationFrame(fn) {this.tick = fn;}
  async requestReferenceSpace(type) {
    if (window.failSpace) {
      window.attempts.push(type);
      throw new Error('reference space unavailable');
    }
    if (window.interrupt) await this.end();
    return {getOffsetReferenceSpace:offset=>offset};
  }
  async end() {this.dispatchEvent(new Event('end'));}
}
Object.defineProperty(navigator,'xr',{value:{
  isSessionSupported:()=>window.failSpace
    ? new Promise(resolve=>window.finishProbe=resolve) : Promise.resolve(true),
  requestSession:async()=>window.active=new Session()
}});
"""
# Fixed frame count avoids depending on real-time canvas capture under load.
def solid_clip(color):
    data = check_output([
        "ffmpeg", "-nostdin", "-loglevel", "error", "-f", "lavfi",
        "-i", f"color=c={color}:s=160x90:r=10", "-frames:v", "4",
        "-c:v", "libvpx", "-an", "-f", "webm", "pipe:1",
    ])
    return b64encode(data).decode("ascii")


exercise = """async clips => {
  const el=id=>document.getElementById(id);
  const check=(ok,label)=>{if(!ok)throw Error(label)};
  el('players').value='local';
  el('first').value='2';
  el('new-game').click();
  window.interrupt=true;
  await el('vr').onclick();
  await Promise.resolve();
  check(!active.tick && el('exit-vr').hidden && !el('vr').hidden && !el('vr').disabled,
        'interrupted launch must restore desktop controls');
  window.interrupt=false;
  // Ending a failed launch may initiate a slow capability check.
  window.attempts=[];
  window.failSpace=true;
  await el('vr').onclick();
  window.failSpace=false;
  check(attempts.join(',')==='local-floor,local','missing local fallback');
  if(window.finishProbe)window.finishProbe(true);
  await Promise.resolve();
  check(!active.tick && !el('vr').disabled && el('exit-vr').hidden,'retry unavailable');
  check(el('status').textContent.includes('VR launch failed'),'lost launch failure message');
  const pose = new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,1.22,0,1]);
  const views=[0,120].map(x=>({x,projectionMatrix:pose,transform:{inverse:{matrix:pose}}}));
  let previous;
  for (const hidden of [true,false]) {
    el('toggleTVs').click();
    const sharedStandby=window.sharedPixel;
    let sharedTrack;
    if(!hidden){
      // Exercise the actual preview and texture with a silent, in-memory video stream.
      const source=document.createElement('canvas');
      source.width=160; source.height=90;
      const ctx=source.getContext('2d');
      const stream=source.captureStream(15);
      sharedTrack=stream.getVideoTracks()[0];
      sharedTrack.getSettings=()=>({displaySurface:'browser'});
      const devices=navigator.mediaDevices;
      const original=devices.getDisplayMedia;
      try{
        devices.getDisplayMedia=async()=>stream;
        el('twitchMenu').click();
        const accepted=el('twitchMirror').onclick();
        ctx.fillStyle='lime';
        ctx.fillRect(0,0,160,90);
        await accepted;
        check(el('twitchPreview').srcObject===stream,'missing shared preview');
        el('twitchClose').click();
      }finally{ devices.getDisplayMedia=original; }
    }
    await el('vr').onclick();
    check(active.tick && !el('exit-vr').hidden,'launch');
    check(!el('status').textContent,'stale launch error after retry');
    const input={targetRayMode:'tracked-pointer',targetRaySpace:{},
      handedness:hidden?'left':'right',gamepad:{buttons:[],axes:[0,0]}};
    active.inputSources=[input];
    let x=.023625,z=.307125;
    const frame={
      getViewerPose:()=>({transform:{matrix:pose},views}),
      getPose:()=>({transform:{matrix:new Float32Array(
        [1,0,0,0,0,0,-1,0,0,1,0,0,x,1.3,z,1])}})
    };
    const standbyPixel=window.tvPixel;
    const onStandby=()=>standbyPixel.every((value,i)=>window.tvPixel[i]===value);
    // Stop at the first decoded frame. A presentation callback can arrive
    // after a short clip ends under load, when the next URL is already active.
    const waitFrame=(player,channel)=>new Promise((resolve,reject)=>{
      const expected=player.src;
      const listeners=new AbortController();
      let retry;
      const timer=setTimeout(()=>finish('fixture timeout'),5000);
      function finish(error){
        clearTimeout(timer);
        cancelAnimationFrame(retry);
        listeners.abort();
        if(error)return reject(Error(error));
        resolve();
      }
      player.addEventListener('error',()=>finish('fixture decode failed'),
                              {signal:listeners.signal});
      player.addEventListener('loadeddata',()=>{
        player.pause();
        const probe=document.createElement('canvas').getContext('2d');
        function checkFrame(){
          if(player.currentSrc!==expected || player.readyState<2 || !player.videoWidth)
            return finish('unexpected fixture source or missing decoded frame');
          // Chromium can leave the canvas transparent just after loadeddata.
          // Retry only an empty draw, never an incorrect color or TV texture.
          probe.drawImage(player,0,0,1,1);
          const pixel=probe.getImageData(0,0,1,1).data;
          if(pixel[3]===0){
            retry=requestAnimationFrame(checkFrame);
            return;
          }
          if(pixel[channel]<=230 || pixel[2-channel]>=30)
            return finish('unexpected decoded fixture pixel '+pixel);
          finish();
        }
        checkFrame();
      },{once:true,signal:listeners.signal});
    });
    if(!hidden){
      const files=new DataTransfer();
      for(const color of ['red','blue']){
        const bytes=Uint8Array.from(atob(clips[color]),c=>c.charCodeAt(0));
        files.items.add(new File([bytes],color+'.webm',{type:'video/webm'}));
      }
      el('fileTV').files=files.files;
      el('fileTV').onchange();
      const player=el('screen').querySelector('video');
      await waitFrame(player,0);
    }
    window.tvDraws=0; window.tableDraws=0;
    active.tick(100,frame);
    check(window.tableDraws===2,"one game table per eye");
    check(document.querySelector("canvas").getContext("webgl").getError()===0,"WebGL error");
    check(window.tvDraws===(hidden?0:4),'two TV draws per eye only when visible');
    if(!hidden){
      const red=()=>window.tvPixel[0]>230 && window.tvPixel[2]<30;
      check(red(),'missing local frame');
      check(window.sharedPixel[1]>230 && window.sharedPixel[0]<30 &&
            window.sharedPixel[2]<30,'shared TV lost its frame during VR launch');
      // Simulate a temporary interruption without ending the capture.
      Object.defineProperty(sharedTrack,'muted',{value:true,configurable:true});
      active.tick(100.25,frame);
      check(sharedStandby.every((v,i)=>window.sharedPixel[i]===v),
            'muted share retained its last frame');
      check(red() && el('twitchPreview').srcObject.getVideoTracks()[0]===sharedTrack,
            'temporary mute interrupted playback or detached capture');
      delete sharedTrack.muted;
      active.tick(100.5,frame);
      check(window.sharedPixel[1]>230 && window.sharedPixel[0]<30 &&
            window.sharedPixel[2]<30,'shared frame did not return after mute');
      // stop() alone does not dispatch the browser's external termination event.
      sharedTrack.stop();
      sharedTrack.dispatchEvent(new Event('ended'));
      active.tick(101,frame);
      check(!el('twitchPreview').srcObject && el('twitchPreview').hidden &&
            !el('twitchMirror').disabled,'ended share still attached');
      check(sharedStandby.every((v,i)=>window.sharedPixel[i]===v),
            'ended share retained its last frame');
      check(red(),'ending share interrupted local video');
      const player=el('screen').querySelector('video');
      const first=player.src;
      el('trackTV').selectedIndex=1;
      el('replayTV').click();
      await waitFrame(player,2);
      active.tick(102,frame);
      check(window.tvPixel[2]>230 && window.tvPixel[0]<30,'missing blue frame after switch');
      const second=player.src;
      check(first!==second && window.revoked.has(first),'first URL not released');
      // Resume from the sampled frame and let Chromium deliver a real ended event.
      async function finishTrack(){
        const ended=new Promise((resolve,reject)=>{
          const timer=setTimeout(()=>reject(Error('track did not end')),5000);
          player.addEventListener('ended',()=>{
            clearTimeout(timer);
            resolve();
          },{once:true});
        });
        await Promise.all([player.play(),ended]);
      }
      el('repeatTV').checked=true;
      await finishTrack();
      await waitFrame(player,0);
      active.tick(104,frame);
      check(red() && el('trackTV').selectedIndex===0,'repeat did not restore first frame');
      const last=player.src;
      check(last!==second && window.revoked.has(second),'second URL not released');
      el('repeatTV').checked=false;
      await finishTrack();
      await waitFrame(player,2);
      active.tick(106,frame);
      check(el('trackTV').selectedIndex===1 && window.tvPixel[2]>230 &&
            window.tvPixel[0]<30,'automatic advance did not show blue');
      const finalURL=player.src;
      check(window.revoked.has(last),'repeated track URL not released');
      await finishTrack();
      check(player.ended && player.src===finalURL && el('trackTV').selectedIndex===1,
            'playlist restarted with repeat disabled');
      // Appending to an exhausted queue starts the added file immediately.
      const broken=new DataTransfer();
      broken.items.add(new File(['invalid'],'broken.webm',{type:'video/webm'}));
      const failed=new Promise((resolve,reject)=>{
        const timer=setTimeout(()=>reject(Error('missing decode failure')),5000);
        player.addEventListener('error',()=>{
          clearTimeout(timer);
          resolve();
        },{once:true});
      });
      el('fileTV').files=broken.files;
      el('fileTV').onchange();
      await failed;
      const failedURL=player.src;
      check(player.error && el('tvnote').textContent.includes('Cannot play'),
            'missing playback error');
      check(!el('remote').open && window.revoked.has(finalURL),
            'failed track opened a dialog in VR or retained previous URL');
      active.tick(107,frame);
      check(onStandby(),'old frame visible after error');
      el('trackTV').selectedIndex=0;
      el('replayTV').click();
      await waitFrame(player,0);
      active.tick(108,frame);
      check(red() && !player.error && !el('tvnote').textContent,
            'failed to recover playback after invalid file');
      check(window.revoked.has(failedURL),'failed track URL not released');
      const recoveredURL=player.src;
      el('offTV').click();
      check(window.revoked.has(recoveredURL),'final URL not released');
      check(!player.hasAttribute('src') && player.paused,'video still active');
      check(onStandby(),'VR retained the last local frame after TV off');
    }
    // Observe the actual reference-space offset without rendering extra eyes.
    const key=(type,key,code)=>document.querySelector('canvas').dispatchEvent(
      new KeyboardEvent(type,{key,code,bubbles:true,cancelable:true}));
    let height;
    const sample={...frame,getViewerPose(space){
      if(space.position) height=space.position.y;
      return {transform:{matrix:pose},views:[]};
    }};
    key('keydown','x','KeyX');
    key('keyup','x','KeyX');
    active.tick(110,sample);
    check(Math.abs(height+.4572)<1e-5,'keyboard crouch');
    key('keydown','b','KeyB');
    active.tick(120,sample);
    check(Math.abs(height+.4572)<1e-5,'keyboard B changed crouch');
    key('keyup','b','KeyB');
    input.gamepad.buttons[5]={pressed:true};
    active.tick(130,sample);
    check(Math.abs(height-.43)<1e-5,'controller B did not stand');
    input.gamepad.buttons[5].pressed=false;
    key('keydown',' ','Space');
    key('keyup',' ','Space');
    active.tick(140,sample);
    check(height>.43,'Space did not jump');
    const fire=name=>active.dispatchEvent(Object.assign(new Event(name),{frame,inputSource:input}));
    let time=140;
    function verifyMirror(pawnZ){
      const draws=window.piecePass=[];
      active.tick(time+=10,frame);
      window.piecePass=null;
      const ratio=Math.sqrt(1000/Math.PI)*.3048*42/400/(.756/16);
      const near=(a,b)=>Math.abs(a-b)<1e-5;
      for(const view of views){
        const eye=draws.filter(d=>d.eye===view.x);
        const table=eye.filter(d=>d.scale.every(s=>s===0));
        const floor=eye.filter(d=>d.scale.every(s=>near(s,.254/.075)));
        check(eye.length===128 && table.length===64 && floor.length===64,'XR piece counts');
        const mirrors=new Map(floor.map(d=>[d.piece,d]));
        for(const {piece,buffer,pos:[px,lift,pz]} of table){
          const copy=mirrors.get(piece);
          check(buffer && copy?.buffer===buffer,'XR carpet mesh mismatch');
          mirrors.delete(piece);
          const [cx,cy,cz]=copy.pos;
          check(near(cx,px*ratio) && near(cz,pz*ratio) &&
                near(cy,.006+.0127+lift*.254/.075),'XR carpet position mismatch');
        }
        check(table.some(({pos})=>near(pos[0],.023625) && near(pos[2],pawnZ)),
              'XR pawn missing after move or undo');
      }
    }
    // A window switch may interrupt a trigger without an XR visibility event.
    fire('selectstart'); fire('selectend');
    z=.259875;
    fire('selectstart');
    window.dispatchEvent(new Event('blur'));
    fire('selectend');
    check(el('history').children.length===0,'blur committed a stale destination tap');
    z=.307125;
    fire('selectstart');
    window.dispatchEvent(new Event('blur'));
    // No release arrives for this drag. The next fresh press must still work.
    fire('selectstart');
    z=.259875;
    fire('selectend');
    check(el('history').children.length===1,'interrupted trigger blocked fresh drag');
    x=.32; z=.335;
    fire('selectstart'); fire('selectend');
    check(el('history').children.length===0,'undo after interrupted trigger');
    x=.023625; z=.307125;
    for(const lost of [{...sample,getPose:()=>null},{...sample,getViewerPose:()=>null}]){
      fire('selectstart');
      active.tick(time+=10,lost);
      z=.259875;
      active.tick(time+=10,sample);
      fire('selectend');
      check(el('history').children.length===0,'tracking gap committed a pawn move');
      z=.307125;
    }
    fire('selectstart');
    if(previous){
      previous.visibilityState='hidden';
      previous.dispatchEvent(new Event('visibilitychange'));
    }
    // Looking away from the board with a tracked ray must preserve the drag.
    z=1.5;
    active.tick(time+=10,sample);
    z=.259875;
    fire('selectend');
    check(el('history').children.length===1,'pawn drop');
    verifyMirror(.259875);
    if(previous){
      x=.32; z=.335;
      previous.dispatchEvent(Object.assign(new Event('selectstart'),{frame,inputSource:previous.inputSources[0]}));
      check(el('history').children.length===1,'ended session undid a new session move');
    }
    x=.32; z=.335;
    fire('selectstart'); fire('selectend');
    check(el('history').children.length===0,'table undo');
    verifyMirror(.307125);
    x=.32; z=.305;
    fire('selectstart');
    await Promise.resolve();
    check(el('exit-vr').hidden && !el('vr').hidden,'exit');
    previous=active;
    const late=active.tick;
    active.tick=null;
    late(time+10,{getViewerPose(){throw Error('read pose after exit')}});
    check(!active.tick,'ended session scheduled another frame');
  }
}"""
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                      args=["--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 400, "height": 360})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.add_init_script(mock)
    page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=html)
               if route.request.is_navigation_request() else route.abort())
    page.goto("https://game.test/cyber-chess-2/", timeout=60000)
    page.wait_for_function("window.carpetLoaded")
    page.evaluate(exercise, {c: solid_clip(c) for c in ("red", "blue")})
    assert not errors, errors
    browser.close()
    print("Simulated XR sessions passed with TVs hidden and visible")
