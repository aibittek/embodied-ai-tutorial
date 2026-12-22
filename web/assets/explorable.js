// ========== 可探索图文共享引擎（无依赖，SVG + rAF） ==========
// 用法：
//   var S={a:1};
//   var f=EX.fig('f1',{w:640,h:360,state:S,
//     handles:function(S){ return {a:{x:100,y:200}}; },   // 可拖动把手（可选）
//     onDrag:function(S,key,p,w,h){ S.a=...; },            // 拖动时改状态
//     draw:function(S,w,h){ return '<svg 内部字符串>'; },
//     after:function(S){ /* 更新读数条 */ }
//   });
//   EX.anim(S,{a:5},600,function(){ f.render(); });
window.EX=(function(){
'use strict';
function esc(v){return String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function fmt(n,d){d=(d===undefined)?2:d;return (+n).toFixed(d);}

function line(x1,y1,x2,y2,c,w,dash,op){
 return '<line x1="'+fmt(x1,1)+'" y1="'+fmt(y1,1)+'" x2="'+fmt(x2,1)+'" y2="'+fmt(y2,1)+'" stroke="'+c+'" stroke-width="'+(w||2)+'" stroke-linecap="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+(op?' opacity="'+op+'"':'')+'/>';
}
function poly(pts,c,w,dash){
 return '<polyline points="'+pts.map(function(p){return fmt(p[0],1)+','+fmt(p[1],1);}).join(' ')+'" fill="none" stroke="'+c+'" stroke-width="'+(w||2)+'" stroke-linecap="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';
}
function arrow(x1,y1,x2,y2,c,w,dash){
 var dx=x2-x1,dy=y2-y1,len=Math.hypot(dx,dy);
 if(len<1)return '';
 var ux=dx/len,uy=dy/len,hl=Math.min(12,len*0.5),hw=5;
 var bx=x2-ux*hl,by=y2-uy*hl;
 var lx=bx-uy*hw,ly=by+ux*hw,rx=bx+uy*hw,ry=by-ux*hw;
 return line(x1,y1,bx,by,c,w,dash)+'<polygon points="'+fmt(x2,1)+','+fmt(y2,1)+' '+fmt(lx,1)+','+fmt(ly,1)+' '+fmt(rx,1)+','+fmt(ry,1)+'" fill="'+c+'"/>';
}
function circle(cx,cy,r,fill,stroke,sw){
 return '<circle cx="'+fmt(cx,1)+'" cy="'+fmt(cy,1)+'" r="'+r+'" fill="'+(fill||'none')+'"'+(stroke?' stroke="'+stroke+'" stroke-width="'+(sw||2)+'"':'')+'/>';
}
function box(x,y,w,h,fill,stroke,rx){
 return '<rect x="'+fmt(x,1)+'" y="'+fmt(y,1)+'" width="'+fmt(w,1)+'" height="'+fmt(h,1)+'" rx="'+(rx===undefined?8:rx)+'" fill="'+(fill||'var(--bg-soft)')+'"'+(stroke?' stroke="'+stroke+'" stroke-width="1.5"':'')+'/>';
}
/* cls: 'a'(蓝) 'b'(青) 'am'(琥珀) 'vi'(紫) 'ro'(玫) 'muted' 'pri'(主文字) 'mono' */
function txt(x,y,str,cls,anchor,size){
 var fill={a:'var(--accent-blue)',b:'var(--accent-teal)',am:'var(--accent-amber)',vi:'var(--accent-violet)',ro:'var(--accent-rose)',muted:'var(--text-secondary)',pri:'var(--text-primary)'}[cls]||cls||'var(--text-secondary)';
 var fw=(cls==='muted'||cls==='mono')?500:700;
 var ff=(cls==='mono')?"font-family:'Cascadia Code',Consolas,monospace;":"";
 return '<text x="'+fmt(x,1)+'" y="'+fmt(y,1)+'" fill="'+fill+'" font-size="'+(size||13)+'" font-weight="'+fw+'"'+(anchor?' text-anchor="'+anchor+'"':'')+' style="'+ff+'">'+esc(str)+'</text>';
}
/* 可拖动把手 */
function knob(x,y,c){
 return '<circle cx="'+fmt(x,1)+'" cy="'+fmt(y,1)+'" r="12" fill="var(--bg-card)" stroke="'+c+'" stroke-width="2.4"/>'+circle(x,y,4.3,c);
}
/* 平面网格 + 坐标轴（原点 ox,oy，间距 step，x/y 范围按像素覆盖） */
function grid(w,h,ox,oy,step){
 var s='',i,x,y;
 for(x=ox%step;x<w;x+=step) s+=line(x,0,x,h,'var(--border)',1,null,'.55');
 for(y=oy%step;y<h;y+=step) s+=line(0,y,w,y,'var(--border)',1,null,'.55');
 s+=line(0,oy,w,oy,'var(--text-muted)',1.2)+line(ox,0,ox,h,'var(--text-muted)',1.2);
 return s;
}
/* 支架形（单刀双掷/开关类共用）：画一个圆角标签 */
function tag(x,y,str,cls,bg){
 var w=str.length*13+16;
 return box(x-w/2,y-11,w,22,bg||'var(--bg-card)','var(--border)',7)+txt(x,y+4,str,cls,'middle',12);
}

function fig(id,opt){
 var svg=document.getElementById(id);
 if(!svg)return null;
 var W=opt.w||660,H=opt.h||380,S=opt.state||{};
 function render(){
  try{ svg.innerHTML=opt.draw(S,W,H); }catch(err){ svg.innerHTML=''; console.error(err); }
  if(opt.after)opt.after(S);
 }
 function pt(e){var r=svg.getBoundingClientRect();return {x:(e.clientX-r.left)/r.width*W,y:(e.clientY-r.top)/r.height*H};}
 var active=null;
 if(opt.handles){
  svg.addEventListener('pointerdown',function(e){
   var p=pt(e),hs=opt.handles(S);
   for(var k in hs){ if(Math.hypot(p.x-hs[k].x,p.y-hs[k].y)<34){active=k;try{svg.setPointerCapture(e.pointerId);}catch(_){}e.preventDefault();break;} }
  });
  svg.addEventListener('pointermove',function(e){
   if(!active)return;
   var p=pt(e);
   if(opt.onDrag){opt.onDrag(S,active,p,W,H);render();}
  });
  function up(){active=null;}
  svg.addEventListener('pointerup',up);svg.addEventListener('pointercancel',up);
  svg.addEventListener('pointermove',function(e){
   if(active)return;
   var p=pt(e),hs=opt.handles(S),hit=false;
   for(var k in hs){ if(Math.hypot(p.x-hs[k].x,p.y-hs[k].y)<34){hit=true;break;} }
   svg.style.cursor=hit?'grab':'default';
  });
 }
 render();
 return {render:render,S:S,svg:svg,w:W,h:H};
}

/* 对 S 中出现的数值键做补间 */
function anim(S,to,dur,fn){
 var start={},k;
 for(k in to)start[k]=S[k];
 var t0=performance.now();
 function tick(t){
  var x=Math.min(1,(t-t0)/(dur||600));
  x=x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
  for(k in to)S[k]=start[k]+(to[k]-start[k])*x;
  if(fn)fn(S);
  if(x<1)requestAnimationFrame(tick);
 }
 requestAnimationFrame(tick);
}
return {line:line,poly:poly,arrow:arrow,circle:circle,box:box,txt:txt,knob:knob,grid:grid,tag:tag,fig:fig,anim:anim,fmt:fmt,esc:esc};
})();
