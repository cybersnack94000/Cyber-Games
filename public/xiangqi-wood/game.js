"use strict";

const names = ["North", "East", "South", "West"];
const colors = ["#0b0b0d", "#765000", "#9a4c22", "#206650"];
const fills = ["#121215", "#efbb23", "#fff0d1", "#1b684e"];
const symbols = {R:"車", H:"馬", E:"象", A:"士", G:"將", C:"炮", S:"卒"};
const pieceNames = {R:"chariot", H:"horse", E:"elephant", A:"bodyguard", G:"general", C:"cannon", S:"soldier"};
const values = {R:9,H:4,E:2,A:2,G:100,C:5,S:2};
const forward = [[0,1],[-1,0],[0,-1],[1,0]];
const straight = [[0,1],[1,0],[0,-1],[-1,0]];
const palette = [
  ["#2f201a","#cf9a61","#603917","#f8e6c3"],
  ["#fff","#f3f3f3","#171717","#101010"],
  ["#fff8e5","#f5d492","#76501f","#4b310d"],
  ["#eef9f0","#b9dfc5","#29654e","#164f39"],
  ["#111d34","#263d62","#abbcda","#e3edff"]
];
const key = (x,y) => x + 19*y;
function zone(x,y) {
  if (x<0 || y<0 || x>18 || y>18) return -2;
  if (x>=5 && x<=13) return y<5 ? 0 : y>13 ? 2 : -1;
  if (y>=5 && y<=13) return x<5 ? 3 : 1;
  return -2;
}
function home(side,file,rank) {
  return [[13-file,rank],[18-rank,13-file],[5+file,18-rank],[rank,5+file]][side];
}
const points = [];
for (let y=0;y<19;y++) for(let x=0;x<19;x++) {
  if(zone(x,y)!==-2) points.push([x,y]);
}
const palaces = names.map((_,side)=>new Set([0,1,2].flatMap(rank=>[3,4,5].map(file=>key(...home(side,file,rank))))));
let moveHistory;
let pieces, turn, active, direction, solo, selection, last, cursor, timer;
function setup() {
  pieces = new Map();
  moveHistory = [];
  names.forEach((_,side)=>{
    function add(type,file,rank) {
      const [x,y]=home(side,file,rank);
      pieces.set(key(x,y),{type,side,x,y,crossed:false});
    }
    [..."RHEAGAEHR"].forEach((type,i)=>add(type,i,0));
    [1,7].forEach(i=>add("C",i,2));
    [0,2,4,6,8].forEach(i=>add("S",i,3));
  });
  active = new Set([0,1,2,3]);
  turn = 0;
  selection = last = cursor = null;
}

function canMove(piece,x,y) {
  const area=zone(x,y);
  const destination=pieces.get(key(x,y));
  if(area===-2 || destination?.side===piece.side) return false;
  const dx=x-piece.x, dy=y-piece.y, a=Math.abs(dx), b=Math.abs(dy);
  switch(piece.type) {
    case "S": {
      if(piece.crossed) return a+b===1 && area!==piece.side;
      const [fx,fy]=forward[piece.side];
      return dx===fx && dy===fy;
    }
    case "G": return a+b===1 && palaces[piece.side].has(key(x,y));
    case "A": return a===1 && b===1 && palaces[piece.side].has(key(x,y));
    case "E": return a===2 && b===2 && area===piece.side && !pieces.has(key(x-dx/2,y-dy/2));
    case "H": {
      if(a*b!==2 || a+b!==3) return false;
      // A horse must land in the center before crossing into another wing.
      const origin=zone(piece.x,piece.y);
      if(origin>=0 && area>=0 && origin!==area) return false;
      const lx=piece.x+(a===2?Math.sign(dx):0), ly=piece.y+(b===2?Math.sign(dy):0);
      return zone(lx,ly)!==-2 && !pieces.has(key(lx,ly));
    }
    case "R":
    case "C": {
      if((dx===0)===(dy===0)) return false;
      const sx=Math.sign(dx), sy=Math.sign(dy);
      let screens=0;
      for(let i=1;i<a+b;i++){
        const px=piece.x+i*sx, py=piece.y+i*sy;
        if(zone(px,py)===-2) return false;
        if(pieces.has(key(px,py))) screens++;
      }
      return screens===(piece.type==="C" && destination ? 1 : 0);
    }
  }
}
function general(side) {
  for(const p of pieces.values()) if(p.side===side && p.type==="G") return p;
}
function attacked(p) {
  for(const enemy of pieces.values()) {
    if(enemy.side!==p.side && canMove(enemy,p.x,p.y)) return true;
  }
  return false;
}
function inCheck(side) {
  const king=general(side);
  return Boolean(king && attacked(king));
}
function placed(p,x,y) {
  return {...p,x,y,crossed:p.crossed || (p.type==="S" && zone(x,y)===-1)};
}
function simulate(p,x,y,evaluate) {
  const before=pieces;
  pieces=new Map(before);
  const target=pieces.get(key(x,y));
  pieces.delete(key(p.x,p.y));
  if(target?.type==="G") {
    for(const [id,other] of pieces) if(other.side===target.side) pieces.delete(id);
  }
  pieces.set(key(x,y),placed(p,x,y));
  try { return evaluate(); }
  finally { pieces=before; }
}
function legal(p,x,y) {
  return canMove(p,x,y) && simulate(p,x,y,()=>!inCheck(p.side));
}
function opponentCanGiveCheck(side) {
  for(const enemy of pieces.values()) {
    if(enemy.side===side) continue;
    for(const [x,y] of points) {
      if(canMove(enemy,x,y) && simulate(enemy,x,y,()=>inCheck(side) && !inCheck(enemy.side))) return true;
    }
  }
  return false;
}
function movesFor(side) {
  const moves=[];
  for(const p of pieces.values()) if(p.side===side) {
    for(const [x,y] of points) if(legal(p,x,y)) moves.push({p,x,y});
  }
  return moves;
}
function eliminate(side) {
  active.delete(side);
  for(const [id,p] of pieces) if(p.side===side) pieces.delete(id);
}
function move({p,x,y}) {
  if (!solo || turn === 0) rememberPreviousMove();
  const taken=pieces.get(key(x,y));
  last=[[p.x,p.y],[x,y]];
  moveHistory.push({side:p.side,type:p.type,from:last[0],to:last[1],
    capture:taken ? {side:taken.side,type:taken.type} : null});
  pieces.delete(key(p.x,p.y));
  if(taken?.type==="G") eliminate(taken.side);
  pieces.set(key(x,y),placed(p,x,y));
  selection=null;
  while(active.size>1) {
    turn=(turn+direction+4)%4;
    if(!active.has(turn)) continue;
    if(movesFor(turn).length) break;
    eliminate(turn);
  }
  refresh();
}
function avoidsTrade(type,target,threatened) {
  return threatened && (type==="C" || type==="R") && target!=="R" && target!=="G";
}
function aiMove() {
  const defending=inCheck(turn);
  const ranked=movesFor(turn).map(candidate=>{
    const {p,x,y}=candidate;
    const taken=pieces.get(key(x,y));
    const protectedPiece=p.type==="C" || p.type==="R";
    let chariotRecapture=false;
    const threatened=simulate(p,x,y,()=>{
      const advanced=pieces.get(key(x,y));
      if(!protectedPiece) return attacked(advanced);
      const attackers=[...pieces.values()].filter(enemy=>enemy.side!==p.side && legal(enemy,x,y));
      chariotRecapture=attackers.some(enemy=>enemy.type==="R");
      return attackers.length>0;
    });
    const progress=Math.abs(p.x-9)+Math.abs(p.y-9)-Math.abs(x-9)-Math.abs(y-9);
    const score=(taken?values[taken.type]*2:0)-(threatened?values[p.type]*1.5:0)+progress*.16+Math.random()*.85;
    // Prefer the general's defenders when resolving check. The safety
    // search below still takes priority over preserving any piece.
    const defender=defending && (p.type==="E" || p.type==="A");
    const poorTrade=avoidsTrade(p.type,taken?.type,threatened);
    const cannonRetreat=p.type==="C" && !threatened &&
      [...pieces.values()].some(enemy=>enemy.side!==p.side && legal(enemy,p.x,p.y));
    const sacrificesChariot=p.type==="R" && taken?.type!=="G" && chariotRecapture;
    return {candidate,poorTrade,sacrificesChariot,score:score+(defender?2:0)+(cannonRetreat?2:0)};
  }).sort((a,b)=>Number(a.poorTrade)-Number(b.poorTrade) || b.score-a.score);
  if(!ranked.length) return;
  const safer=ranked.filter(move=>!move.sacrificesChariot);
  const choices=safer.length?safer:ranked;
  for(const {candidate} of choices) {
    const {p,x,y}=candidate;
    if(!simulate(p,x,y,()=>opponentCanGiveCheck(p.side))) {
      move(candidate);
      return;
    }
  }
  move(choices[0].candidate);
}

const board=document.querySelector("#board");
const ctx=board.getContext("2d");
const status=document.querySelector("#status");
const order=document.querySelector("#order");
const theme=document.querySelector("#theme");
const mode=document.querySelector("#mode");
const turnDirection=document.querySelector("#direction");
const px=n=>46+46*n;
function line(a,b) {
  ctx.beginPath();
  ctx.moveTo(px(a[0]),px(a[1]));
  ctx.lineTo(px(b[0]),px(b[1]));
  ctx.stroke();
}
function circle(x,y,r,fill,stroke) {
  ctx.beginPath();
  ctx.arc(px(x),px(y),r,0,2*Math.PI);
  ctx.fillStyle=fill;
  ctx.fill();
  if(stroke){ctx.strokeStyle=stroke;ctx.stroke();}
}
function woodSurface() {
  const outer=27, inner=257, farInner=663, farOuter=893;
  const edge=[
    [inner,outer],[farInner,outer],[farInner,inner],[farOuter,inner],
    [farOuter,farInner],[farInner,farInner],[farInner,farOuter],[inner,farOuter],
    [inner,farInner],[outer,farInner],[outer,inner],[inner,inner]
  ];
  ctx.beginPath();
  edge.forEach(([x,y],i)=>i===0?ctx.moveTo(x,y):ctx.lineTo(x,y));
  ctx.closePath();
  ctx.save();
  ctx.shadowBlur=20;
  ctx.shadowOffsetY=8;
  ctx.shadowColor="#140a06";
  const varnish=ctx.createLinearGradient(160,0,760,920);
  varnish.addColorStop(0,"#eed0a0");
  varnish.addColorStop(.48,"#cd975d");
  varnish.addColorStop(1,"#ae723e");
  ctx.fillStyle=varnish;
  ctx.fill();
  ctx.restore();
  ctx.save();
  ctx.clip();
  for(let i=0;i<310;i++){
    const x=i*3;
    const sway=Math.sin(i*2.31)*7;
    ctx.beginPath();
    ctx.moveTo(x,0);
    ctx.bezierCurveTo(x+sway,260,x-sway,660,x+3,920);
    ctx.strokeStyle=i%3===0?"#ffe2b33a":"#54270621";
    ctx.lineWidth=i%7===0?1.8:.65;
    ctx.stroke();
  }
  ctx.restore();
  ctx.beginPath();
  edge.forEach(([x,y],i)=>i===0?ctx.moveTo(x,y):ctx.lineTo(x,y));
  ctx.closePath();
  ctx.strokeStyle="#865027";
  ctx.lineWidth=4;
  ctx.lineJoin="round";
  ctx.stroke();
}
function draw() {
  const [background,surface,grid,ink]=palette[theme.selectedIndex];
  ctx.fillStyle=background;
  ctx.fillRect(0,0,920,920);
  const wood=theme.selectedIndex===0;
  if(wood) woodSurface();
  else {
    ctx.fillStyle=surface;
    ctx.fillRect(px(5)-19,px(0)-19,8*46+38,18*46+38);
    ctx.fillRect(px(0)-19,px(5)-19,18*46+38,8*46+38);
  }
  ctx.lineWidth=1.5;
  ctx.strokeStyle=grid;
  for(const [x,y] of points) for(const [dx,dy] of [[1,0],[0,1]]) {
    const target=zone(x+dx,y+dy);
    if(target===-2) continue;
    ctx.setLineDash(target===zone(x,y)?[]:[5,5]);
    line([x,y],[x+dx,y+dy]);
  }
  ctx.setLineDash([]);
  names.forEach((_,s)=>{
    line(home(s,3,0),home(s,5,2));
    line(home(s,5,0),home(s,3,2));
  });
  ctx.textAlign="center";
  ctx.textBaseline="middle";
  ctx.font="700 22px system-ui";
  for(const [x,y] of last??[]) circle(x,y,21,"#d7aa52","#8f6018");
  for(const p of pieces.values()){
    const {x,y,type,side}=p;
    if(wood) {
      circle(x+.045,y+.095,20,"#27140eb0");
      const top=ctx.createRadialGradient(px(x)-6,px(y)-8,2,px(x),px(y),21);
      top.addColorStop(0,["#252528","#ffe279","#ad6242","#477455"][side]);
      top.addColorStop(1,["#080809","#d99b16","#612619","#203d2b"][side]);
      circle(x,y,19,top,"#27160d");
      circle(x,y,15,"#0000","#ffe0ac80");
    } else circle(x,y,19,fills[side],side===2?"#a85d32":"#fff8");
    ctx.fillStyle=side===1?"#382400":wood?"#ffe9bd":side===2?"#532b16":"#fff";
    ctx.font="700 26px serif";
    ctx.fillText(side===2 ? ({G:"帥",E:"相",A:"仕",S:"兵"}[type]??symbols[type]) : symbols[type],px(x),px(y));
  }
  for(const side of active) {
    if(inCheck(side)){
      const king=general(side);
      ctx.lineWidth=3;
      circle(king.x,king.y,22,"#0000","#ea3c42");
    }
  }
  if(selection) {
    circle(selection.x,selection.y,21,"#ffffff00","#e8a014");
    for(const [x,y] of points) if(legal(selection,x,y)){
      if(pieces.has(key(x,y))) circle(x,y,21,"#ffffff00","#e8a014");
      else circle(x,y,5,wood?grid:ink);
    }
  }
  if(cursor && document.activeElement===board) circle(...cursor,23,"#0000","#de7914");
}
function intersectionId([x,y]) {
  // The reference diagram reserves 353–361 for the last South row.
  const rowStart = [1,10,19,28,37,46,65,84,103,122,141,160,179,198,217,226,235,244,353];
  const firstColumn = y<5 || y>13 ? 5 : 0;
  return rowStart[y] + x - firstColumn;
}
function renderMoveHistory() {
  const list=document.querySelector("#move-history");
  const empty=document.querySelector("#move-history-empty");
  empty.hidden=moveHistory.length>0;
  const entries=moveHistory.map(({side,type,from,to,capture})=>{
    const entry=document.createElement("li");
    const action=capture ? ` · captured ${names[capture.side]} ${pieceNames[capture.type]}` : "";
    entry.textContent=`${names[side]} ${pieceNames[type]} ${intersectionId(from)} → ${intersectionId(to)}${action}`;
    return entry;
  });
  list.replaceChildren(...entries);
  list.scrollTop=list.scrollHeight;
}
let previousMove=null;
const takeback=document.querySelector("#takeback");
const nextTurn=document.querySelector("#nextTurn");
function rememberPreviousMove() {
  previousMove={pieces:new Map(pieces),active:new Set(active),turn,last,historyLength:moveHistory.length};
}
takeback.addEventListener("click",()=>{
  if(takeback.disabled||!previousMove)return;
  const {historyLength}=previousMove;
  ({pieces,active,turn,last}=previousMove);
  previousMove=null;
  selection=null;
  moveHistory.length=historyLength;
  refresh();
});
function updateCheckNotice(show, canRespond) {
  const notice=document.querySelector("#checkNotice");
  const checkedSides=show?names.filter((_,side)=>active.has(side) && inCheck(side)):[];
  const reply=canRespond && checkedSides.includes(names[turn])?" · Choose a legal reply.":"";
  const message=checkedSides.length?`将军 Check · ${checkedSides.join(", ")}${reply}`:"";
  if(notice.textContent!==message) notice.textContent=message;
}
function refresh() {
  renderMoveHistory();
  clearTimeout(timer);
  const winner=active.size===1 ? [...active][0] : null;
  status.textContent=winner!==null ? names[winner]+" wins" : names[turn]+(solo?(turn===0?" · Your turn":" · Computer thinking"):" to move");
  const next=[1,2,3].map(step=>(turn+direction*step+4)%4).find(side=>active.has(side));
  nextTurn.textContent=winner!==null||next===undefined?"":`Up next · ${names[next]}${solo&&next===0?" · You":""}`;
  takeback.disabled=!previousMove||winner!==null||(solo&&turn!==0);
  const checked=winner===null && inCheck(turn);
  updateCheckNotice(winner===null, !solo || turn===0);
  status.style.color=checked?"#a8212a":colors[winner??turn];
  order.textContent=(direction===1?names:[names[0],names[3],names[2],names[1]]).join(" → ");
  draw();
  if(winner===null && solo && turn!==0) timer=setTimeout(aiMove,360);
}
function choose(x,y) {
  const p=pieces.get(key(x,y));
  if(active.size===1 || (solo && turn!==0)) return;
  if(p?.side===turn) selection=selection===p?null:p;
  else if(selection && legal(selection,x,y)) {move({p:selection,x,y});return;}
  else selection=null;
  draw();
}
board.addEventListener("click",event=>{
  const rect=board.getBoundingClientRect();
  const x=Math.round(((event.clientX-rect.left)*920/rect.width-46)/46);
  const y=Math.round(((event.clientY-rect.top)*920/rect.height-46)/46);
  if(zone(x,y)!==-2) {cursor=null;choose(x,y);}
});
board.addEventListener("keydown",event=>{
  const steps={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]};
  const [x,y]=cursor??home(turn,4,0);
  if(steps[event.key]){
    event.preventDefault();
    const [dx,dy]=steps[event.key];
    cursor=zone(x+dx,y+dy)===-2?[x,y]:[x+dx,y+dy];
    const p=pieces.get(key(...cursor));
    board.setAttribute("aria-label",p?names[p.side]+" "+pieceNames[p.type]:"Empty point "+cursor.join(", "));
    draw();
  } else if(event.key==="Enter" || event.key===" "){
    event.preventDefault();
    choose(x,y);
  }
});
board.addEventListener("blur",draw);
theme.addEventListener("change",draw);
document.querySelector("#restart").addEventListener("click",start);
function start() {
  previousMove=null;
  direction=Number(turnDirection.value);
  solo=mode.value==="solo";
  setup();
  refresh();
}
start();

{
  const menuToggle = document.querySelector("#menu-toggle");
  const menu = document.querySelector("#game-menu");
  const layout = document.querySelector("#game-layout");
  menuToggle.addEventListener("click", () => {
    menu.hidden = !menu.hidden;
    layout.classList.toggle("menu-hidden", menu.hidden);
    menuToggle.setAttribute("aria-expanded", String(!menu.hidden));
    menuToggle.textContent = menu.hidden ? "Show menu" : "Hide menu";
  });
}
