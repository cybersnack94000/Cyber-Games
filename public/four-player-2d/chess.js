function chess(document, table = null){
  const teams=['north','east','south','west'];
  const labels={north:'North',east:'East',south:'South',west:'West'};
  const colorNames={north:'Black',east:'Blue',south:'White',west:'Green'};
  const colors={north:'#111820',east:'#1682e8',south:'#f8fafc',west:'#168447'};
  const back=['R','N','B','Q','K','B','N','R'];
  const glyph={K:'♚',Q:'♛',R:'♜',B:'♝',N:'♞',P:'♟'};
  const names={K:'king',Q:'queen',R:'rook',B:'bishop',N:'knight',P:'pawn'};
  const boardEl=document?.getElementById('board');
  const statusEl=document?.getElementById('status');
  const historyEl=document?.getElementById('history');
  let state, selected=null, moves=[], direction='cw', first='north', humanSeat='north', order=[], turnIndex=0, turnNumber=1, gameOver=false, aiTimer=null;
  const key=(r,c)=>`${r},${c}`;
  const parse=(k)=>k.split(',').map(Number);
  const active=(r,c)=>r>=0&&r<16&&c>=0&&c<16&&((r>=4&&r<12&&c>=4&&c<12)||(r<4&&c>=4&&c<12)||(r>=12&&r<16&&c>=4&&c<12)||(r>=4&&r<12&&c<4)||(r>=4&&r<12&&c>=12));
  const current=()=>order[turnIndex];
  const teamClass=t=>t;
  const grid=(r,c)=>[r+1,c+1];
  const pawnVectors={north:[1,0],south:[-1,0],west:[0,1],east:[0,-1]};
  const inCenter=(r,c)=>r>=4&&r<12&&c>=4&&c<12;
  function inHome(team,r,c){if(team==='north')return r>=0&&r<4&&c>=4&&c<12;if(team==='south')return r>=12&&r<16&&c>=4&&c<12;if(team==='west')return c>=0&&c<4&&r>=4&&r<12;return c>=12&&c<16&&r>=4&&r<12}
  function inOtherSide(team,r,c){return active(r,c)&&!inCenter(r,c)&&!inHome(team,r,c)}
  function makeStart(){
    const b=new Map();
    const put=(r,c,t,p)=>b.set(key(r,c),{team:t,type:p,moved:false,crossedD:false});
    for(let i=0;i<8;i++){
      put(0,4+i,'north',back[7-i]);put(1,4+i,'north','P');
      put(15,4+i,'south',back[i]);put(14,4+i,'south','P');
      put(4+i,0,'west',back[i]);put(4+i,1,'west','P');
      put(4+i,15,'east',back[7-i]);put(4+i,14,'east','P');
    }
    return b;
  }
  function setupOrder(){
    const base=direction==='cw'?['north','east','south','west']:['north','west','south','east'];
    const at=base.indexOf(first);return at<0?base:base.slice(at).concat(base.slice(0,at));
  }
  let previousMove = null;
  function startGame(message='New game started.'){
    previousMove=null;
    if(aiTimer){clearTimeout(aiTimer);aiTimer=null}
    order=setupOrder();turnIndex=0;turnNumber=1;gameOver=false;selected=null;moves=[];
    state={pieces:makeStart(),alive:Object.fromEntries(teams.map(t=>[t,true]))};
    historyEl.innerHTML=''; addHistory(message); render(); setStatus(`${labels[current()]} (${colorNames[current()]})${current()===humanSeat?' — your turn. Click a piece, then a highlighted square.':' — AI is choosing a move…'}`); scheduleAI();
  }
  function addHistory(s){if(!document){events.unshift(s);return}const li=document.createElement('li');li.textContent=s;historyEl.prepend(li);}
  function setStatus(s){if(statusEl)statusEl.textContent=s;}
  // Number only playable squares, left to right across each row.
  const squareNumbers=new Map();
  for(let r=0;r<16;r++){
    for(let c=0;c<16;c++){
      if(active(r,c))squareNumbers.set(key(r,c),squareNumbers.size+1);
    }
  }
  function cellLabel(r,c){return `row ${r+1}, column ${c+1}`;}
  // Rule 1: Board coordinates are reference labels and stay off the board.
  // Wing depth runs A–D from the outer edge toward the center.
  // The long edges run 1–8 left to right (North/South) or top to bottom (West/East).
  // The center retains its implicit 1–64 verbal reference, starting at the top left.
  function render(){if(!document)return;
    boardEl.innerHTML='';
    for(let r=0;r<16;r++)for(let c=0;c<16;c++){
      if(!active(r,c))continue;
      const [gr,gc]=grid(r,c),btn=document.createElement('button');btn.type='button';btn.className='cell '+(((r+c)%2===0)?'dark':'light');btn.style.gridRow=String(gr);btn.style.gridColumn=String(gc);btn.setAttribute('role','gridcell');
      const p=state.pieces.get(key(r,c));
      if(p){const span=document.createElement('span');span.className=`piece ${teamClass(p.team)}`;span.textContent=glyph[p.type];btn.appendChild(span);btn.setAttribute('aria-label',`${labels[p.team]} ${names[p.type]} at ${cellLabel(r,c)}`)}else btn.setAttribute('aria-label',`Empty square ${cellLabel(r,c)}`);
      if(selected===key(r,c))btn.classList.add('selected');
      const target=moves.find(m=>m.r===r&&m.c===c);if(target)btn.classList.add(state.pieces.has(key(r,c))?'capture-target':'target');
      btn.addEventListener('click',()=>clickCell(r,c));boardEl.appendChild(btn);
    }
    renderHeader();renderSeats();
  }
  function renderHeader(){
    const t=current();
    const next=order.slice(turnIndex+1).concat(order.slice(0,turnIndex)).find(team=>state.alive[team]);
    document.getElementById('nextTurn').textContent=gameOver||!next||(table&&!table.started())?'':`Up next · ${labels[next]}${next===humanSeat?' · You':''}`;
    document.getElementById('takeback').disabled=gameOver||!previousMove||t!==humanSeat;
    document.getElementById('turnText').textContent=gameOver?'Game over':`${labels[t]}${t===humanSeat?' · You':table?'':' · AI'} to move${inCheck(t)?' · Check':''}`;
    const dot=document.getElementById('turnDot');dot.style.background=colors[t];dot.style.borderColor=t==='south'?'#69768a':'#ffffffb8';
    document.getElementById('turnMeta').textContent=`Turn ${turnNumber} · ${direction==='cw'?'Clockwise':'Counterclockwise'}`;
    const count=teams.filter(x=>state.alive[x]).length;document.getElementById('playersPill').textContent=`${count} player${count===1?'':'s'} active`;
    document.getElementById('orderText').textContent=order.map(x=>labels[x]).join(' → ');
    const s=document.getElementById('selectionText');s.textContent=selected?'Choose a highlighted square, or select another piece.':'Select one of your pieces to see its moves.';
  }
  function renderSeats(){const wrap=document.getElementById('seatList');wrap.innerHTML='';for(const t of teams){const d=document.createElement('div');d.className='seat'+(state.alive[t]?'':' out');d.innerHTML=`<span class="swatch ${t}"></span><span>${labels[t]} · ${colorNames[t]}</span><span style="margin-left:auto;color:${state.alive[t]?'#44d39a':'#fa6b7d'}">${state.alive[t]?(t===humanSeat?'You':table?table.seatLabel(t):'AI'):'Out'}</span>`;wrap.appendChild(d)}}
  function castlePositions(team){
    const vertical=team==='north'||team==='south';
    const fixed=team==='north'?0:team==='south'?15:team==='west'?0:15;
    const at=n=>vertical?{r:fixed,c:n}:{r:n,c:fixed};
    const kingIndex=team==='north'||team==='east'?7:8;
    const options=[['left',4,-1],['right',11,1]].map(([side,rookIndex,step])=>{
      const transit=at(kingIndex+step);
      const between=[];
      for(let i=kingIndex+step;i!==rookIndex;i+=step)between.push(at(i));
      return {side,rook:at(rookIndex),kingTo:at(kingIndex+2*step),rookTo:transit,between,transit};
    });
    return {king:at(kingIndex),options};
  }
  function attacksSquare(fr,fc,p,r,c){
    const dr=r-fr,dc=c-fc;
    if(!active(r,c)||(!dr&&!dc))return false;
    if(p.type==='P'){
      const [fdr,fdc]=pawnVectors[p.team];
      if(!(p.crossedD||inCenter(fr,fc)))return fdr!==0?dr===fdr&&Math.abs(dc)===1:dc===fdc&&Math.abs(dr)===1;
      const directions=[[-fdr,-fdc],...(fdr!==0?[[0,-1],[0,1]]:[[-1,0],[1,0]])];
      return directions.some(([ar,ac])=>dr===ar&&dc===ac);
    }
    if(p.type==='N')return Math.abs(dr)===2&&Math.abs(dc)===1||Math.abs(dr)===1&&Math.abs(dc)===2;
    if(p.type==='K')return Math.max(Math.abs(dr),Math.abs(dc))===1;
    const orthogonal=dr===0||dc===0,diagonal=Math.abs(dr)===Math.abs(dc);
    if(p.type==='R'&&!orthogonal||p.type==='B'&&!diagonal||p.type==='Q'&&!orthogonal&&!diagonal)return false;
    const sr=Math.sign(dr),sc=Math.sign(dc);let rr=fr+sr,cc=fc+sc;
    while(active(rr,cc)){
      if(rr===r&&cc===c)return true;
      if(state.pieces.has(key(rr,cc)))return false;
      rr+=sr;cc+=sc;
    }
    return false;
  }
  function threatened(r,c,team,types=null){
    for(const [pos,p] of state.pieces){
      if(p.team===team||!state.alive[p.team]||(types&&!types.includes(p.type)))continue;
      const [fr,fc]=parse(pos);
      if(attacksSquare(fr,fc,p,r,c))return true;
    }
    return false;
  }
  function inCheck(team){
    for(const [pos,p] of state.pieces){
      if(p.team===team&&p.type==='K')return threatened(...parse(pos),team);
    }
    return false;
  }
  function afterMove(from,r,c,castle,inspect){
    const before=state.pieces;
    const captured=before.get(key(r,c));
    state.pieces=new Map(before);
    try{
      const piece=state.pieces.get(from);
      state.pieces.delete(from);
      if(captured?.type==='K'){
        for(const [pos,p] of state.pieces)if(p.team===captured.team)state.pieces.delete(pos);
      }
      state.pieces.set(key(r,c),piece);
      if(castle){
        const rook=state.pieces.get(castle.rookFrom);
        state.pieces.delete(castle.rookFrom);
        state.pieces.set(castle.rookTo,rook);
      }
      return inspect();
    }finally{state.pieces=before;}
  }
  function castleMovesFor(team,r,c,p){
    const layout=castlePositions(team),home=layout.king;
    if(r!==home.r||c!==home.c||p.moved||inCheck(team))return [];
    const result=[];
    for(const option of layout.options){
      const king=state.pieces.get(key(home.r,home.c)),rook=state.pieces.get(key(option.rook.r,option.rook.c));
      if(!king||king.type!=='K'||king.team!==team||!rook||rook.type!=='R'||rook.team!==team||rook.moved)continue;
      if(option.between.some(pos=>state.pieces.has(key(pos.r,pos.c))))continue;
      if(afterMove(key(r,c),option.transit.r,option.transit.c,null,()=>inCheck(team)))continue;
      result.push({r:option.kingTo.r,c:option.kingTo.c,castle:{rookFrom:key(option.rook.r,option.rook.c),rookTo:key(option.rookTo.r,option.rookTo.c),side:option.side}});
    }
    return result;
  }
  function movesFor(r,c,p){
    const result=[],own=p.team;
    const add=(rr,cc,sliding=false)=>{if(!active(rr,cc))return false;const target=state.pieces.get(key(rr,cc));if(target?.team===own)return false;result.push({r:rr,c:cc});return !target;};
    const line=(dr,dc)=>{let rr=r+dr,cc=c+dc;while(active(rr,cc)){if(!add(rr,cc,true))break;rr+=dr;cc+=dc;}};
    if(p.type==='N'){for(const [dr,dc] of [[-2,-1],[-2,1],[-1,-2],[-1,2],[1,-2],[1,2],[2,-1],[2,1]])add(r+dr,c+dc)}
    if(p.type==='K'){for(let dr=-1;dr<=1;dr++)for(let dc=-1;dc<=1;dc++)if(dr||dc)add(r+dr,c+dc);result.push(...castleMovesFor(own,r,c,p))}
    if(p.type==='R'||p.type==='Q'){line(-1,0);line(1,0);line(0,-1);line(0,1)}
    if(p.type==='B'||p.type==='Q'){line(-1,-1);line(-1,1);line(1,-1);line(1,1)}
    if(p.type==='P'){
      const [dr,dc]=pawnVectors[own];
      if(p.crossedD||inCenter(r,c)){
        const directions=[['forward',dr,dc],['backward',-dr,-dc],['sideways',dr===0?-1:0,dc===0?-1:0],['sideways',dr===0?1:0,dc===0?1:0]];
        for(const [kind,vr,vc] of directions){const rr=r+vr,cc=c+vc;if(!active(rr,cc))continue;const target=state.pieces.get(key(rr,cc));
          if(!target){if(!inHome(own,rr,cc))result.push({r:rr,c:cc});continue}
          if(target.team!==own&&kind!=='forward'&&(inCenter(rr,cc)||inHome(own,rr,cc)||inOtherSide(own,rr,cc)))result.push({r:rr,c:cc});
        }
      }else{
        const oneR=r+dr,oneC=c+dc;
        if(active(oneR,oneC)&&!state.pieces.has(key(oneR,oneC))){result.push({r:oneR,c:oneC});const start={north:r===1,south:r===14,west:c===1,east:c===14}[own];const twoR=r+2*dr,twoC=c+2*dc;if(start&&active(twoR,twoC)&&!state.pieces.has(key(twoR,twoC)))result.push({r:twoR,c:twoC})}
        const diagonals=dr!==0?[[dr,-1],[dr,1]]:[[-1,dc],[1,dc]];
        for(const [vr,vc] of diagonals){const rr=r+vr,cc=c+vc;if(active(rr,cc)&&state.pieces.get(key(rr,cc))?.team!==own&&state.pieces.has(key(rr,cc)))result.push({r:rr,c:cc})}
      }
    }
    return result.filter(move=>afterMove(key(r,c),move.r,move.c,move.castle,()=>!inCheck(own)));
  }
  function clickCell(r,c){
    if(gameOver||current()!==humanSeat||(table&&!table.canMove()))return;const k=key(r,c),p=state.pieces.get(k),t=current();
    if(selected){const chosen=moves.find(m=>m.r===r&&m.c===c);if(chosen){if(table)table.move(selected,r,c);else makeMove(selected,r,c,chosen.castle);return}}
    if(p&&p.team===t){selected=k;moves=movesFor(r,c,p);render();return}
    selected=null;moves=[];render();
  }
  function makeMove(from,r,c,castle=null){
    if(document && !table && current()===humanSeat) previousMove={
      state:structuredClone(state), turnIndex, turnNumber, gameOver, historyLength:historyEl.childElementCount
    };
    const p=state.pieces.get(from),targetKey=key(r,c),captured=state.pieces.get(targetKey);
    const movingType=p.type;
    state.pieces.delete(from);p.moved=true;
    if(p.type==='P'&&inCenter(r,c))p.crossedD=true;
    if(castle){const rook=state.pieces.get(castle.rookFrom);state.pieces.delete(castle.rookFrom);if(rook){rook.moved=true;state.pieces.set(castle.rookTo,rook)}}
    let promoted=false;
    if(p.type==='P'&&((p.team==='north'&&r===15)||(p.team==='south'&&r===0)||(p.team==='west'&&c===15)||(p.team==='east'&&c===0))){p.type='Q';promoted=true}
    state.pieces.set(targetKey,p);selected=null;moves=[];
    const route=`${squareNumbers.get(from)} → ${squareNumbers.get(targetKey)}`;
    let event=castle
      ? `${labels[p.team]} castled (king ${route}, rook ${squareNumbers.get(castle.rookFrom)} → ${squareNumbers.get(castle.rookTo)})`
      : `${labels[p.team]} ${names[movingType]} ${route}`;
    if(captured){event+=` and captured ${labels[captured.team]} ${names[captured.type]}`;if(captured.type==='K'){eliminate(captured.team);event+=`; ${labels[captured.team]} is out`}}
    if(promoted)event+='; pawn promoted to queen';
    addHistory(event+'.');
    if(finishIfDecided()){render();announceTurn();return;}
    advance();settleTurn();render();announceTurn();scheduleAI();
  }
  function eliminate(team){
    state.alive[team]=false;
    for(const [pos,p] of state.pieces)if(p.team===team)state.pieces.delete(pos);
  }
  function finishIfDecided(){
    const remaining=teams.filter(team=>state.alive[team]);
    if(remaining.length!==1)return false;
    gameOver=true;
    addHistory(labels[remaining[0]]+' wins the game.');
    return true;
  }
  function settleTurn(){
    let passes=0;
    while(!gameOver){
      const team=current();
      if(legalMovesFor(team).length)return;
      if(inCheck(team)){
        eliminate(team);
        addHistory(labels[team]+' is checkmated and out.');
        if(finishIfDecided())return;
        passes=0;
      }else{
        addHistory(labels[team]+' had no legal move and passed.');
        if(++passes===teams.filter(t=>state.alive[t]).length){
          gameOver=true;
          addHistory('Draw. No remaining player has a legal move.');
          return;
        }
      }
      advance();
    }
  }
  function announceTurn(){
    const team=current();
    if(gameOver){
      const remaining=teams.filter(t=>state.alive[t]);
      setStatus(remaining.length===1?labels[remaining[0]]+' wins.':'Draw. No legal moves.');
      return;
    }
    setStatus(labels[team]+(team===humanSeat?' — your turn.':' AI is choosing a move…')+
      (inCheck(team)?' King in check.':''));
  }
  function legalMovesFor(team){const out=[];for(const [from,p] of state.pieces){if(p.team!==team)continue;const [r,c]=parse(from);for(const to of movesFor(r,c,p))out.push({from,r:to.r,c:to.c,piece:p,captured:state.pieces.get(key(to.r,to.c)),castle:to.castle})}return out}
  function chooseAIMove(team){
    const candidates=legalMovesFor(team);if(!candidates.length)return null;
    const value={P:1,N:3,B:3,R:5,Q:9,K:1000};
    const defending=inCheck(team);
    for(const m of candidates){let score=Math.random()*0.7; if(m.captured)score+=m.captured.type==='K'?10000:value[m.captured.type]*2.2; if(m.piece.type==='P'){
        const [dr,dc]=({north:[1,0],south:[-1,0],west:[0,1],east:[0,-1]})[team];
        const [fr,fc]=parse(m.from); score+=Math.max(0,(m.r-fr)*dr+(m.c-fc)*dc)*0.08;
        if((team==='north'&&m.r===15)||(team==='south'&&m.r===0)||(team==='west'&&m.c===15)||(team==='east'&&m.c===0))score+=12;
      }
      const centerR=7.5,centerC=7.5;score+=(7.5-Math.abs(m.r-centerR)+7.5-Math.abs(m.c-centerC))*0.015;
      const risk=afterMove(m.from,m.r,m.c,m.castle,()=>{
        let exposedQueens=0;
        for(const [pos,p] of state.pieces){
          if(p.team===team&&p.type==='Q'&&threatened(...parse(pos),team,['P','N','B','R']))exposedQueens++;
        }
        const knightExposed=m.piece.type==='N'&&threatened(m.r,m.c,team);
        let knightPressure=0;
        if(m.piece.type==='N'){
          for(const [pos,p] of state.pieces){
            if(p.team!==team&&['R','Q','K'].includes(p.type)&&attacksSquare(m.r,m.c,m.piece,...parse(pos)))knightPressure++;
          }
        }
        return {exposedQueens,knightExposed,knightPressure};
      });
      if(m.captured?.type!=='K'){
        score-=risk.exposedQueens*2500;
        if(risk.knightExposed&&!['R','Q'].includes(m.captured?.type))score-=100;
        if(!risk.knightExposed)score+=risk.knightPressure*2;
        if(defending&&m.piece.type!=='K'&&!m.captured)score+=80-value[m.piece.type]*8;
      }
      m.score=score;
    }
    candidates.sort((a,b)=>b.score-a.score);const best=candidates[0].score;const shortlist=candidates.filter(m=>m.score>=best-0.6);return shortlist[Math.floor(Math.random()*shortlist.length)];
  }
  function scheduleAI(){
    if(!document||table||gameOver||current()===humanSeat||aiTimer)return;
    aiTimer=setTimeout(()=>{
      aiTimer=null;
      const move=chooseAIMove(current());
      if(move)makeMove(move.from,move.r,move.c,move.castle);
    },450);
  }
  function advance(){
    for(let n=0;n<order.length;n++){turnIndex=(turnIndex+1)%order.length;if(turnIndex===0)turnNumber++;if(state.alive[current()])return}
  }
  let events = [];
  function restore(snapshot){
    ({direction,order,turnIndex,turnNumber,gameOver}=snapshot);
    state={pieces:new Map(snapshot.pieces),alive:snapshot.alive};
    selected=null;moves=[];events=snapshot.events;
  }
  if(!document){
    direction=table.direction;
    first=table.first;
    order=setupOrder();
    turnIndex=0;turnNumber=1;
    state={pieces:makeStart(),alive:Object.fromEntries(teams.map(t=>[t,true]))};
    if(table.snapshot)restore(table.snapshot);
    return {
      turn:current,
      snapshot:()=>({direction,order,turnIndex,turnNumber,gameOver,pieces:[...state.pieces],alive:state.alive,events:events.slice(0,25)}),
      play(from,r,c){
        if(gameOver||typeof from!=='string'||!Number.isInteger(r)||!Number.isInteger(c))return false;
        const p=state.pieces.get(from);
        if(p?.team!==current())return false;
        const [fr,fc]=parse(from);
        const move=movesFor(fr,fc,p).find(m=>m.r===r&&m.c===c);
        if(!move)return false;
        makeMove(from,r,c,move.castle);return true;
      },
      computerTurns(seats){
        settleTurn();
        for(let i=0;i<4&&!gameOver&&!seats[current()];i++){
          const move=chooseAIMove(current());
          if(move)makeMove(move.from,move.r,move.c,move.castle);
        }
      }
    };
  }
  if(table)return {
    update(snapshot,seat,status,repaint){
      if(repaint){
        restore(snapshot);
        humanSeat=seat;
        historyEl.replaceChildren();
        [...events].reverse().forEach(addHistory);
        render();
      }
      setStatus(status);
    }
  };
  document.getElementById('takeback').addEventListener('click',()=>{
    if(!previousMove||gameOver||current()!==humanSeat)return;
    clearTimeout(aiTimer);aiTimer=null;
    const {historyLength}=previousMove;
    ({state,turnIndex,turnNumber,gameOver}=previousMove);
    previousMove=null;
    selected=null;moves=[];
    while(historyEl.childElementCount>historyLength)historyEl.firstElementChild.remove();
    render();announceTurn();scheduleAI();
  });
  document.getElementById('newGame').addEventListener('click',()=>startGame());
  document.getElementById('applyOptions').addEventListener('click',()=>{direction=document.getElementById('direction').value;first=document.getElementById('firstPlayer').value;humanSeat=document.getElementById('humanSeat').value;startGame(`Options applied. You play ${labels[humanSeat]}; ${labels[first]} starts; ${direction==='cw'?'clockwise':'counterclockwise'} order.`)});
  startGame();
}

chess(document);
