"""Run the static Four Player VR Chess page with synthetic XR and real WebGL."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright, expect

mock = """
WebGLRenderingContext.prototype.makeXRCompatible=async()=>{};
window.XRWebGLLayer=class {
  constructor(session,gl){this.gl=gl;this.framebuffer=null}
  getViewport(eye){return {x:eye.x,y:0,width:120,height:120}}
};
class Session extends EventTarget {
  visibilityState="visible";
  inputSources=[{targetRaySpace:{}}];
  updateRenderState(state){this.renderState=state}
  async requestReferenceSpace(){
    if(window.interrupt)await this.end();
    return {};
  }
  requestAnimationFrame(fn){this.tick=fn}
  async end(){this.dispatchEvent(new Event('end'))}
}
Object.defineProperty(navigator,'xr',{value:{
  isSessionSupported:async()=>true,
  requestSession:async()=>window.active=new Session()
}});
"""
exercise = """async () => {
  const el=id=>document.getElementById(id);
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const enter=el('enterVR');
  window.interrupt=true;
  enter.click();
  await new Promise(resolve=>setTimeout(resolve,0));
  check(!enter.disabled && !active.tick,'exit during setup blocked retry');
  window.interrupt=false;
  enter.click();
  await new Promise(resolve=>setTimeout(resolve,0));
  check(active.tick && enter.disabled,'VR retry');
  const matrix=new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]);
  const views=[0,120].map(x=>({x,projectionMatrix:matrix,transform:{inverse:{matrix}}}));
  let col=8,row=14;
  const frame={session:active,
    getViewerPose:()=>({transform:{position:{x:0,y:1.6,z:0}},views}),
    getPose:()=>({transform:{matrix:new Float32Array([
      1,0,0,0,0,0,-1,0,0,1,0,0,(col-7.5)*.98/16,1.4,-.94+(row-7.5)*.98/16,1])}})};
  let time=0;
  const draw=()=>{
    active.tick(time+=16,frame);
    check(active.renderState.baseLayer.gl.getError()===0,'WebGL error');
  };
  const fire=(name,x,y)=>{
    col=x;row=y;
    active.dispatchEvent(Object.assign(new Event(name),{inputSource:active.inputSources[0],frame}));
  };
  const board=()=>Array.from(document.querySelectorAll('#board .cell'),c=>c.getAttribute('aria-label')).join('|');
  const initial=board();
  draw();
  const visibility=state=>{
    active.visibilityState=state;
    active.dispatchEvent(new Event('visibilitychange'));
  };
  for(const interrupt of [
    ()=>active.tick(time+=16,{...frame,getPose:()=>null}),
    ()=>active.tick(time+=16,{...frame,getViewerPose:()=>null}),
    ()=>{visibility('visible-blurred');visibility('visible')},
    ()=>active.dispatchEvent(Object.assign(new Event('inputsourceschange'),{removed:active.inputSources}))
  ]){
    fire('selectstart',8,14);
    interrupt();
    draw();
    fire('select',8,13);
    check(board()===initial,'interrupted drag moved a pawn');
  }
  visibility('visible-blurred');
  fire('selectstart',14,1);fire('select',14,1);
  visibility('visible');
  check(enter.disabled,'overlay triggered exit');
  fire('selectstart',1,14);fire('select',14,1);
  check(enter.disabled,'release over another control exited VR');
  fire('selectstart',8,14);fire('select',8,14);
  await Promise.resolve();
  draw();
  fire('selectstart',8,13);
  active.tick(time+=16,{...frame,getPose:()=>null});
  fire('select',8,13);
  check(board()===initial,'interrupted tap committed a move');
  fire('selectstart',8,13);fire('select',8,13);
  await Promise.resolve();
  draw();
  check(el('turnText').textContent.includes('West'),'fresh destination tap');
  for(const [x,y,u,v,next] of [[1,8,2,8,'North'],[8,1,8,2,'East'],[14,5,13,5,'South']]){
    fire('selectstart',x,y);fire('select',u,v);
    await Promise.resolve();
    draw();
    check(el('turnText').textContent.includes(next),'expected '+next);
  }
  check(board()!==initial,'no moves');
  fire('selectstart',1,14);fire('select',1,14);
  check(board()===initial,'round undo');
  fire('selectstart',13,1);fire('select',14,1);
  check(!enter.disabled,'exit');
  const late=active.tick;
  active.tick=null;
  late(time+16,frame);
  check(!active.tick,'ended session scheduled a frame');
}"""
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which("chromium"),
                                     args=["--enable-unsafe-swiftshader"])
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.add_init_script(mock)
    page.route("**/*", lambda route: route.fulfill(
        path=Path("public/four-player-vr/index.html")) if route.request.is_navigation_request()
        else route.abort())
    page.goto("https://game.test/four-player-vr/")
    page.select_option("#playerMode","local")
    page.select_option("#humanSeat","south")
    page.click("#applyOptions")
    expect(page.locator("#turnText")).to_contain_text("South")
    page.evaluate(exercise)
    assert not errors, errors
    browser.close()
    print("VR interruption, retry, tracking recovery, tap and three drops, undo and exit passed")
