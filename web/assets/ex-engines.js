// ========== 章节互动图引擎（5 种图型，依赖 explorable.css 的样式类，无第三方库） ==========
// 用法：EXF.mount({svg:'fg', ro:'ro', ctrl:'ctrl', pb:'pb', cfg:{k:'plot', ...}})
window.EXF=(function(){
'use strict';
var W=660,H=380;

function esc(v){return String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function L(cfg,zh,en){return (cfg&&cfg.lang==='en')?en:zh;}
function n2(v,d){return (+v).toFixed(d===undefined?2:d);}
function line(x1,y1,x2,y2,c,w,dash){return '<line x1="'+n2(x1,1)+'" y1="'+n2(y1,1)+'" x2="'+n2(x2,1)+'" y2="'+n2(y2,1)+'" stroke="'+c+'" stroke-width="'+(w||1.5)+'"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';}
function txt(x,y,s,c,anchor,size,weight){return '<text x="'+n2(x,1)+'" y="'+n2(y,1)+'" fill="'+c+'" font-size="'+(size||12)+'" font-weight="'+(weight||600)+'"'+(anchor?' text-anchor="'+anchor+'"':'')+'>'+esc(s)+'</text>';}
function rect(x,y,w,h,fill,stroke,rx){return '<rect x="'+n2(x,1)+'" y="'+n2(y,1)+'" width="'+n2(w,1)+'" height="'+n2(h,1)+'" rx="'+(rx===undefined?9:rx)+'" fill="'+fill+'"'+(stroke?' stroke="'+stroke+'" stroke-width="1.6"':'')+'/>';}
function circ(cx,cy,r,fill,stroke,sw){return '<circle cx="'+n2(cx,1)+'" cy="'+n2(cy,1)+'" r="'+n2(r,1)+'" fill="'+(fill||'none')+'"'+(stroke?' stroke="'+stroke+'" stroke-width="'+(sw||2)+'"':'')+'/>';}
function fn(expr,args){return Function.apply(null,args.concat(['with(Math){return ('+expr+');}']));}
function wrap(s,n){var out=[],cur='';for(var i=0;i<s.length;i++){cur+=s[i];if(cur.length>=n){out.push(cur);cur='';}}if(cur)out.push(cur);return out;}
function chips(el,list){
 if(!el)return;
 el.innerHTML=list.filter(Boolean).map(function(c){return '<span class="chip '+(c.c||'')+'"><b>'+esc(c.l)+'</b> '+esc(c.v)+'</span>';}).join('');
}
function slider(parent,label,min,max,step,val,oninput,fmt){
 var box=document.createElement('div');box.className='ctrl';
 box.innerHTML='<label>'+esc(label)+'</label><input type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+val+'"><span class="val"></span>';
 var inp=box.querySelector('input'),out=box.querySelector('.val');
 function upd(){out.textContent=fmt?fmt(+inp.value):(+inp.value).toFixed(2);}
 inp.addEventListener('input',function(){upd();oninput(+inp.value);});
 upd();parent.appendChild(box);return inp;
}
function button(parent,label,cls,onclick){
 var b=document.createElement('button');b.textContent=label;b.className=cls||'';b.addEventListener('click',onclick);parent.appendChild(b);return b;
}

/* ---------- 通用坐标轴 ---------- */
function frame(xr,yr,xlab,ylab){
 var L=56,R=18,T=22,B=38;
 return {
  L:L,R:R,T:T,B:B,xr:xr,yr:yr,
  px:function(x){return L+(x-xr[0])/(xr[1]-xr[0])*(W-L-R);},
  py:function(y){return H-B-(y-yr[0])/(yr[1]-yr[0])*(H-T-B);},
  grid:function(){
   var s='',i,x,y;
   for(i=0;i<=5;i++){x=xr[0]+(xr[1]-xr[0])*i/5;s+=line(this.px(x),T,this.px(x),H-B,'var(--border)',1,'.6');s+=txt(this.px(x),H-B+18,n2(x,Math.abs(xr[1]-xr[0])<3?1:0),'var(--text-muted)','middle',11,500);}
   for(i=0;i<=4;i++){y=yr[0]+(yr[1]-yr[0])*i/4;s+=line(L,this.py(y),W-R,this.py(y),'var(--border)',1,'.6');s+=txt(L-8,this.py(y)+4,n2(y,Math.abs(yr[1]-yr[0])<3?2:(Math.abs(yr[1]-yr[0])<30?1:0)),'var(--text-muted)','end',11,500);}
   s+=line(L,T,L,H-B,'var(--text-muted)',1.3)+line(L,H-B,W-R,H-B,'var(--text-muted)',1.3);
   if(xlab)s+=txt(W-R,T-8,xlab,'var(--text-muted)','end',11.5,600);
   if(ylab)s+=txt(L-46,T+10,ylab,'var(--text-muted)',null,11.5,600);
   return s;
  }
 };
}
function autoY(ys,def){
 var mn=1e9,mx=-1e9,ok=false;
 ys.forEach(function(v){if(isFinite(v)){ok=true;if(v<mn)mn=v;if(v>mx)mx=v;}});
 if(!ok)return def||[-1,1];
 if(mx-mn<1e-9){mn-=1;mx+=1;}
 var p=(mx-mn)*0.12;return [mn-p,mx+p];
}
function path(pts){
 var d='',open=false;
 pts.forEach(function(pt){if(!isFinite(pt[1])){open=false;return;}d+=(open?'L':'M')+n2(pt[0],1)+' '+n2(pt[1],1)+' ';open=true;});
 return d;
}

/* ---------- 1) plot：函数曲线 + 探针 + 参数滑块 ---------- */
function mountPlot(o){
 var svg=o.svg,cfg=o.cfg,p={},probe=cfg.probe||{};
 (cfg.params||[]).forEach(function(q){p[q.k]=q.v;});
 var xr=cfg.xr||[0,6],x0=probe.x===undefined?(xr[0]+xr[1])/2:probe.x;
 var f=fn(cfg.fx,['x','p']);
 function draw(){
  var ys=[],i,N=cfg.n||260;
  for(i=0;i<=N;i++){var x=xr[0]+(xr[1]-xr[0])*i/N;ys.push(f(x,p));}
  var yr=cfg.yr||autoY(ys);
  var F=frame(xr,yr,cfg.xlab||'x',cfg.ylab||'y'),s=F.grid();
  if(cfg.band){ // 阴影区间（如积分/概率）
   var b=cfg.band(xr,p);if(b)s+=rect(F.px(b[0]),F.T,F.px(b[1])-F.px(b[0]),H-F.T-F.B,'var(--bg-tint)','none',0);
  }
  s+='<path d="'+path(ys.map(function(y,i){return [F.px(xr[0]+(xr[1]-xr[0])*i/N),F.py(y)];}))+'" fill="none" stroke="var(--accent-blue)" stroke-width="2.4"/>';
  (cfg.marks||[]).forEach(function(m){
   var mv=(typeof m.x==='number')?m.x:m.x(p);
   s+=line(F.px(mv),F.T,F.px(mv),H-F.B,m.c||'var(--accent-amber)',1.4,'4 4')+txt(F.px(mv)+5,F.T+14,m.l,'am',null,11.5);
  });
  var y=f(x0,p);
  s+=line(F.px(x0),F.T,F.px(x0),H-F.B,'var(--text-muted)',1.2,'3 3')+circ(F.px(x0),F.py(y),5.5,'var(--accent-amber)');
  if(cfg.showSlope){
   var h=1e-4,dy=(f(x0+h,p)-f(x0-h,p))/(2*h);
   var dx=(xr[1]-xr[0])*0.18;
   s+=line(F.px(x0-dx),F.py(y-dy*dx),F.px(x0+dx),F.py(y+dy*dx),'var(--accent-teal)',2)+txt(F.px(x0+dx)+4,F.py(y+dy*dx),'切线','b',null,11.5);
  }
  svg.innerHTML=s;
  var list=[{l:'x',v:n2(x0),c:'am'}];
  (cfg.ro||[]).forEach(function(r){list.push({l:r.l,v:n2(fn(r.e,['x','p'])(x0,p),r.d===undefined?2:r.d),c:r.c||''});});
  chips(o.ro,list);
 }
 slider(o.ctrl,'探针 x',xr[0],xr[1],(xr[1]-xr[0])/200,x0,function(v){x0=v;draw();});
 (cfg.params||[]).forEach(function(q){slider(o.ctrl,q.l,q.min,q.max,q.step,q.v,function(v){p[q.k]=v;draw();});});
 draw();
}

/* ---------- 2) iters：递推轨迹（y 随迭代步数变化） ---------- */
function mountIters(o){
 var svg=o.svg,cfg=o.cfg,p={};
 (cfg.params||[]).forEach(function(q){p[q.k]=q.v;});
 var n=cfg.n||40;
 var step=fn(cfg.step,['y','t','p']);
 function draw(){
  var ys=[cfg.init===undefined?0:cfg.init],y=ys[0],i;
  for(i=0;i<n;i++){y=step(y,i,p);if(!isFinite(y))break;ys.push(y);}
  var yr=cfg.yr||autoY(ys);
  var F=frame([0,n],yr,cfg.xlab||'迭代步数 t',cfg.ylab||'y'),s=F.grid();
  s+='<path d="'+path(ys.map(function(v,i){return [F.px(i),F.py(v)];}))+'" fill="none" stroke="var(--accent-blue)" stroke-width="2.4"/>';
  var last=ys[ys.length-1];
  s+=circ(F.px(ys.length-1),F.py(last),5,'var(--accent-amber)');
  if(cfg.target!==undefined)s+=line(F.px(0),F.py(cfg.target),F.px(n),F.py(cfg.target),'var(--accent-teal)',1.3,'5 4')+txt(F.px(n)-4,F.py(cfg.target)-6,cfg.targetLabel||'目标','b','end',11.5);
  svg.innerHTML=s;
  var list=[{l:cfg.ylab||'y',v:n2(last),c:'am'},{l:'步数',v:String(ys.length-1)}];
  (cfg.ro||[]).forEach(function(r){list.push({l:r.l,v:n2(fn(r.e,['y','t','p'])(last,ys.length-1,p),r.d===undefined?2:r.d),c:r.c||''});});
  chips(o.ro,list);
 }
 (cfg.params||[]).forEach(function(q){slider(o.ctrl,q.l,q.min,q.max,q.step,q.v,function(v){p[q.k]=v;draw();});});
 slider(o.ctrl,'迭代步数',5,cfg.maxN||80,1,n,function(v){n=Math.round(v);draw();});
 draw();
}

/* ---------- 3) steps：状态机步进（格子 + 说明 + 上下步/播放） ---------- */
function mountSteps(o){
 var svg=o.svg,cfg=o.cfg,steps=cfg.steps||[],idx=0,timer=null;
 function draw(){
  var st=steps[idx],keys=Object.keys(st.d||{}),s='',i;
  s+=rect(14,12,W-28,54,'var(--bg-soft)','var(--border)',10);
  wrap(st.t,34).slice(0,2).forEach(function(l,i){s+=txt(28,36+i*20,l,'pri',null,13.5,600);});
  var nc=keys.length<=2?keys.length:(keys.length<=4?2:3);
  var bw=Math.min(168,(W-60-(nc-1)*14)/nc),bh=64,gap=14;
  var rows=Math.ceil(keys.length/nc);
  var totw=nc*bw+(nc-1)*gap, x0=(W-totw)/2, y0=88+Math.max(0,(2-rows))*20;
  keys.forEach(function(k,i){
   var cx=x0+(i%nc)*(bw+gap), cy=y0+Math.floor(i/nc)*(bh+gap), on=(st.hi||[]).indexOf(k)>=0;
   s+=rect(cx,cy,bw,bh,on?'var(--bg-tint)':'var(--bg-soft)',on?'var(--accent-blue)':'var(--border)',9);
   s+=txt(cx+10,cy+20,k,'var(--text-muted)',null,11,600);
   var val=String(st.d[k]);
   s+=txt(cx+bw/2,cy+bh-14,val.length>18?val.slice(0,18)+'…':val,on?'a':'pri','middle',val.length>10?12.5:17,700);
  });
  if(cfg.hint)s+=txt(W/2,H-14,cfg.hint,'var(--text-muted)','middle',11.5,500);
  svg.innerHTML=s;
  chips(o.ro,[{l:L(cfg,'步骤','Step'),v:(idx+1)+' / '+steps.length}].concat(cfg.ro?cfg.ro(st):[]));
 }
 if(o.pb){
  button(o.pb,'↺ '+L(cfg,'重来','Reset'),'',function(){stop();idx=0;draw();});
  button(o.pb,'← '+L(cfg,'上一步','Prev'),'',function(){stop();if(idx>0){idx--;draw();}});
  button(o.pb,L(cfg,'下一步 →','Next →'),'pri',function(){stop();if(idx<steps.length-1){idx++;draw();}});
  button(o.pb,'▶ '+L(cfg,'自动播放','Auto play'),'',function(){if(timer){stop();return;}timer=setInterval(function(){if(idx<steps.length-1){idx++;draw();}else stop();},1400);});
 }
 function stop(){if(timer){clearInterval(timer);timer=null;}}
 draw();
}

/* ---------- 4) blocks：流程/结构框图 + 高亮步进 ---------- */
function mountBlocks(o){
 var svg=o.svg,cfg=o.cfg,nodes=cfg.nodes||[],steps=cfg.steps||[{hi:[],msg:''}],idx=0,timer=null;
 var links=cfg.links||nodes.map(function(_,i){return i<nodes.length-1?[i,i+1]:null;}).filter(Boolean);
 function layout(){
  var n=nodes.length,perRow=n<=4?n:Math.ceil(n/2),rows=Math.ceil(n/perRow);
  var bw=Math.min(150,(W-70-(perRow-1)*26))/1,bh=58,pts=[];
  for(var i=0;i<n;i++){var r=Math.floor(i/perRow),c=i%perRow,cnt=Math.min(perRow,n-r*perRow);
   var tot=cnt*bw+(cnt-1)*26,x0=(W-tot)/2,y0=rows===1?150:(r===0?86:236);
   pts.push({x:x0+c*(bw+26)+bw/2,y:y0,w:bw,h:bh});
  }
  return pts;
 }
 function draw(){
  var st=steps[idx]||{hi:[],msg:''},s='',i;
  var pts=layout();
  links.forEach(function(l){
   var a=pts[l[0]],b=pts[l[1]];if(!a||!b)return;
   if(Math.abs(a.y-b.y)<2){s+=line(a.x+a.w/2,a.y,b.x-b.w/2,b.y,'var(--border-hover)',2);
    s+='<polygon points="'+n2(b.x-b.w/2,1)+','+n2(b.y,1)+' '+n2(b.x-b.w/2-8,1)+','+n2(b.y-5,1)+' '+n2(b.x-b.w/2-8,1)+','+n2(b.y+5,1)+'" fill="var(--border-hover)"/>';
   }else{s+=line(a.x,a.y+a.h/2,b.x,b.y-b.h/2,'var(--border-hover)',2);}
   if(l[2])s+=txt((a.x+b.x)/2,(a.y+b.y)/2-8,l[2],'var(--text-muted)','middle',11,500);
  });
  nodes.forEach(function(nd,i){
   var p=pts[i],on=(st.hi||[]).indexOf(i)>=0;
   s+=rect(p.x-p.w/2,p.y-p.h/2,p.w,p.h,on?'var(--bg-tint)':'var(--bg-card)',on?'var(--accent-blue)':'var(--border)',11);
   s+=txt(p.x,p.y-2,(nd.n.length>10?nd.n.slice(0,10)+'…':nd.n),on?'a':'pri','middle',13,700);
   if(nd.d)s+=txt(p.x,p.y+18,(nd.d.length>16?nd.d.slice(0,16)+'…':nd.d),'var(--text-muted)','middle',10.5,500);
  });
  if(st.msg){wrap(st.msg,40).slice(0,2).forEach(function(l,i){s+=txt(W/2,H-30+i*20,l,'var(--text-secondary)','middle',12.5,600);});}
  svg.innerHTML=s;
  chips(o.ro,[{l:L(cfg,'步骤','Step'),v:(idx+1)+' / '+steps.length}].concat(cfg.ro?cfg.ro(st):[]));
 }
 if(o.pb){
  button(o.pb,'↺ '+L(cfg,'重来','Reset'),'',function(){stop();idx=0;draw();});
  button(o.pb,'← '+L(cfg,'上一步','Prev'),'',function(){stop();if(idx>0){idx--;draw();}});
  button(o.pb,L(cfg,'下一步 →','Next →'),'pri',function(){stop();if(idx<steps.length-1){idx++;draw();}});
  button(o.pb,'▶ '+L(cfg,'自动播放','Auto play'),'',function(){if(timer){stop();return;}timer=setInterval(function(){if(idx<steps.length-1){idx++;draw();}else stop();},1500);});
 }
 function stop(){if(timer){clearInterval(timer);timer=null;}}
 draw();
}

/* ---------- 5) arm：2R 平面臂（正解 / 逆解 / 雅可比 / 轨迹） ---------- */
function mountArm(o){
 var svg=o.svg,cfg=o.cfg,L1=cfg.L1||2,L2=cfg.L2||1.5,mode=cfg.mode||'ik',SC=62,OX=196,OY=300;
 var S={t1:cfg.t1===undefined?1.0:cfg.t1,t2:cfg.t2===undefined?0.6:cfg.t2,tx:cfg.tx===undefined?2.2:cfg.ty===undefined?1.2:cfg.tx,ty:cfg.ty||1.2,u:0.5};
 if(cfg.tx!==undefined)S.tx=cfg.tx;
 var P=function(x,y){return [OX+x*SC,OY-y*SC];};
 function fk(t1,t2){var x=L1*Math.cos(t1)+L2*Math.cos(t1+t2),y=L1*Math.sin(t1)+L2*Math.sin(t1+t2);return [x,y];}
 function draw(){
  var s='',e=[OX,OY],t1=S.t1,t2=S.t2,ch=[];
  // 可达环
  s+=circ(OX,OY,(L1+L2)*SC,'none','var(--border)',1.2)+circ(OX,OY,Math.abs(L1-L2)*SC,'none','var(--border)',1.2);
  s+=line(20,OY,W-20,OY,'var(--border)',1)+line(OX,20,OX,H-20,'var(--border)',1);
  if(mode==='ik'){
   var dx=S.tx,dy=S.ty,d=Math.hypot(dx,dy),reach=(d<=L1+L2+1e-6)&&(d>=Math.abs(L1-L2)-1e-6),a1=0,a2=0;
   if(reach){
    a2=Math.acos(Math.max(-1,Math.min(1,(d*d-L1*L1-L2*L2)/(2*L1*L2))));a1=Math.atan2(dy,dx)-Math.atan2(L2*Math.sin(a2),L1+L2*Math.cos(a2));
   }
   var tp=P(dx,dy);
   s+=circ(tp[0],tp[1],7,'none','var(--accent-rose)')+txt(tp[0]+10,tp[1]-8,L(cfg,'目标','target'),'ro',null,11.5);
   if(reach){var j=P(L1*Math.cos(a1),L1*Math.sin(a1)),ee=P(L1*Math.cos(a1)+L2*Math.cos(a1+a2),L1*Math.sin(a1)+L2*Math.sin(a1+a2));
    s+=line(OX,OY,j[0],j[1],'var(--accent-blue)',5)+line(j[0],j[1],ee[0],ee[1],'var(--accent-teal)',5);
    s+=circ(OX,OY,7,'var(--text-primary)')+circ(j[0],j[1],6,'var(--accent-blue)')+circ(ee[0],ee[1],6,'var(--accent-teal)');
    ch=[{l:'θ1',v:n2(a1*180/Math.PI)+'°',c:'am'},{l:'θ2',v:n2(a2*180/Math.PI)+'°',c:'am'},{l:'d',v:n2(d)}]; 
   }else{
    s+=line(OX,OY,tp[0],tp[1],'var(--accent-rose)',1.6,'5 5');
    s+=txt(W/2,60,L(cfg,'目标在可达范围之外：这个 (x,y) 无解','Target is out of reach: no solution for this (x,y)'),'ro','middle',13);
    ch=[{l:'θ1',v:L(cfg,'无解','n/a'),c:'ro'},{l:'θ2',v:L(cfg,'无解','n/a'),c:'ro'},{l:'d',v:n2(d)}];
   }
  }else if(mode==='jac'){
   var ee2=fk(t1,t2),j2=P(L1*Math.cos(t1),L1*Math.sin(t1)),e2=P(ee2[0],ee2[1]);
   s+=line(OX,OY,j2[0],j2[1],'var(--accent-blue)',5)+line(j2[0],j2[1],e2[0],e2[1],'var(--accent-teal)',5);
   s+=circ(OX,OY,7,'var(--text-primary)')+circ(j2[0],j2[1],6,'var(--accent-blue)')+circ(e2[0],e2[1],6,'var(--accent-teal)');
   var s1=Math.sin(t1),c1=Math.cos(t1),s12=Math.sin(t1+t2),c12=Math.cos(t1+t2);
   var a=-L1*s1-L2*s12,b=-L2*s12,c=L1*c1+L2*c12,d2=L2*c12,det=a*d2-b*c;
   // 末端速度箭头（dθ1=1, dθ2=0）
   s+=line(e2[0],e2[1],e2[0]+a*22,e2[1]+b*22,'var(--accent-violet)',2.2);
   s+=txt(e2[0]+a*22,e2[1]+b*22-6,L(cfg,'只转 θ1 时末端方向','tip direction when only θ1 turns'),'vi',null,11);
   ch=[{l:'末端 x',v:n2(ee2[0])},{l:'末端 y',v:n2(ee2[1])},{l:'det J',v:n2(det),c:Math.abs(det)<0.3?'ro':'am'},
       {l:L(cfg,'状态','state'),v:Math.abs(det)<0.3?L(cfg,'接近奇异','near singular'):L(cfg,'正常','normal'),c:Math.abs(det)<0.3?'ro':'b'}];
  }else{ // traj
   var u=S.u,su=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
   var a1s=cfg.t1, a2s=cfg.t2, a1g=cfg.to1===undefined?1.9:cfg.to1, a2g=cfg.to2===undefined?-0.8:cfg.to2;
   var q1=a1s+(a1g-a1s)*su,q2=a2s+(a2g-a2s)*su;
   [[a1s,a2s,'var(--border)',L(cfg,'起点','start')],[a1g,a2g,'var(--border)',L(cfg,'终点','goal')]].forEach(function(g){
    var ej=fk(g[0],g[1]);var pp=P(ej[0],ej[1]);
    s+=circ(pp[0],pp[1],5,'none',g[2]);
   });
   var cj=P(L1*Math.cos(q1),L1*Math.sin(q1)),ce=P(L1*Math.cos(q1)+L2*Math.cos(q1+q2),L1*Math.sin(q1)+L2*Math.sin(q1+q2));
   s+=line(OX,OY,cj[0],cj[1],'var(--accent-blue)',5)+line(cj[0],cj[1],ce[0],ce[1],'var(--accent-teal)',5);
   s+=circ(OX,OY,7,'var(--text-primary)')+circ(ce[0],ce[1],6,'var(--accent-amber)');
   ch=[{l:'进度 u',v:n2(u),c:'am'},{l:'平滑后的 s',v:n2(su),c:'vi'},{l:'θ1',v:n2(q1*180/Math.PI)+'°'},{l:'θ2',v:n2(q2*180/Math.PI)+'°'}];
  }
  svg.innerHTML=s;chips(o.ro,ch);
 }
 if(mode==='ik'){
  slider(o.ctrl,'目标 x',-0.5,L1+L2+0.5,0.05,S.tx,function(v){S.tx=v;draw();});
  slider(o.ctrl,'目标 y',-0.5,L1+L2+0.5,0.05,S.ty,function(v){S.ty=v;draw();});
 }else if(mode==='jac'){
  slider(o.ctrl,'θ1（度）',-180,180,1,S.t1*180/Math.PI,function(v){S.t1=v*Math.PI/180;draw();});
  slider(o.ctrl,'θ2（度）',-180,180,1,S.t2*180/Math.PI,function(v){S.t2=v*Math.PI/180;draw();});
 }else{
  slider(o.ctrl,'进度 u',0,1,0.01,S.u,function(v){S.u=v;draw();});
 }
 draw();
}

function mount(o){
 var el=function(id){return id?document.getElementById(id):null;};
 o.svg=el(o.svg);o.ro=el(o.ro);o.ctrl=el(o.ctrl);o.pb=el(o.pb);
 if(!o.svg)return;
 var step=document.getElementById('pb');
 if(!o.pb&&step)o.pb=step;
 var k=(o.cfg||{}).k;
 if(k==='plot')mountPlot(o);
 else if(k==='iters')mountIters(o);
 else if(k==='steps')mountSteps(o);
 else if(k==='blocks')mountBlocks(o);
 else if(k==='arm')mountArm(o);
}
return {mount:mount};
})();
