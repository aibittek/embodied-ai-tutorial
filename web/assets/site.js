/* 滚动显现 */
var io=new IntersectionObserver(function(es){
  es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('visible'); io.unobserve(e.target);} });
},{threshold:.12});
document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});

/* 自定义下拉：风格切换 */
var themeTrigger=document.getElementById('themeTrigger');
var themePanel=document.getElementById('themePanel');
function toggleThemePanel(){
  themePanel.classList.toggle('open');
  themeTrigger.classList.toggle('open');
}
themeTrigger.addEventListener('click',toggleThemePanel);
document.addEventListener('click',function(ev){
  if(!themePanel.contains(ev.target)&&!themeTrigger.contains(ev.target)){
    themePanel.classList.remove('open');
    themeTrigger.classList.remove('open');
  }
});

/* 风格选项点击 */
var themeItems=themePanel.querySelectorAll('.dd-item');
var THEME_KEY='pp_theme',LANG_KEY='pp_lang';
function storeSet(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function storeGet(k){try{return localStorage.getItem(k)}catch(e){return null}}
function setTheme(theme){
  document.documentElement.setAttribute('data-theme',theme);
  themeTrigger.setAttribute('data-theme',theme);
  themeItems.forEach(function(i){
    i.classList.toggle('sel',i.getAttribute('data-theme')===theme);
    if(i.getAttribute('data-theme')===theme){
      var key=document.documentElement.getAttribute('data-lang')==='zh'?'data-label-zh':'data-label-en';
      var label=i.getAttribute(key);
      var dv=themeTrigger.querySelector('.dd-value');
      if(label&&dv){dv.textContent=label;}
    }
  });
}
themeItems.forEach(function(item){
  item.addEventListener('click',function(){
    var theme=item.getAttribute('data-theme');
    setTheme(theme);
    storeSet(THEME_KEY,theme);
    /* 关闭面板 */
    themePanel.classList.remove('open');
    themeTrigger.classList.remove('open');
  });
});
/* 恢复上次选择的风格（跨页保持） */
var savedTheme=storeGet(THEME_KEY);
if(savedTheme){ setTheme(savedTheme); }

/* 自定义下拉：语言切换 */
var langTrigger=document.getElementById('langTrigger');
var langPanel=document.getElementById('langPanel');
function toggleLangPanel(){
  langPanel.classList.toggle('open');
  langTrigger.classList.toggle('open');
}
langTrigger.addEventListener('click',toggleLangPanel);
document.addEventListener('click',function(ev){
  if(!langPanel.contains(ev.target)&&!langTrigger.contains(ev.target)){
    langPanel.classList.remove('open');
    langTrigger.classList.remove('open');
  }
});

/* 语言选项点击 */
var langItems=langPanel.querySelectorAll('.dd-item');
function applyLang(){
  var lang=langTrigger.getAttribute('data-lang');
  document.documentElement.setAttribute('data-lang',lang);
  document.documentElement.setAttribute('lang',lang==='zh'?'zh-CN':'en');
  var nodes=document.querySelectorAll('[data-zh],[data-en]');
  nodes.forEach(function(node){
    var key=lang==='zh'?'zh':'en';
    var attr=node.getAttribute('data-'+key);
    if(attr){node.textContent=attr;}
  });
  /* 下拉标签同步 */
  var labels=document.querySelectorAll('.ctrl-label');
  labels.forEach(function(el){
    var key=lang==='zh'?'data-zh':'data-en';
    var attr=el.getAttribute(key);
    if(attr){el.textContent=attr;}
  });
  /* 风格下拉标签同步 */
  var zhOpts=["浅色","暗色","赛博","极光","终端"];
  var enOpts=["Light","Dark","Cyber","Aurora","Terminal"];
  var list=lang==='zh'?zhOpts:enOpts;
  var themeItems2=themePanel.querySelectorAll('.dd-item');
  themeItems2.forEach(function(item,idx){
    var key=lang==='zh'?'data-label-zh':'data-label-en';
    var label=item.getAttribute(key);
    if(label){item.textContent=label;}
    var dv=item.querySelector('.dd-value');if(dv)dv.textContent=label;
  });
  /* 语言下拉标签同步 */
  var langZh=["中文","English"];
  var langEn=["Chinese","English"];
  var lList=lang==='zh'?langZh:langEn;
  var langItems2=langPanel.querySelectorAll('.dd-item');
  langItems2.forEach(function(item,idx){
    var key=lang==='zh'?'data-label-zh':'data-label-en';
    var label=item.getAttribute(key);
    if(label){item.textContent=label;}
    var dv=item.querySelector('.dd-value');if(dv)dv.textContent=label;
  });
}

/* 语言选项点击 */
langItems.forEach(function(item){
  item.addEventListener('click',function(){
    var lang=item.getAttribute('data-lang');
    var prev=document.documentElement.getAttribute('data-lang')||'zh';
    langTrigger.setAttribute('data-lang',lang);
    /* 高亮选中项 */
    langItems.forEach(function(i){i.classList.remove('sel')});
    item.classList.add('sel');
    /* 应用语言 */
    applyLang();
    storeSet(LANG_KEY,lang);
    /* 关闭面板 */
    langPanel.classList.remove('open');
    langTrigger.classList.remove('open');
    /* 语言真的变了：整页重载，让内联脚本按新语言重新渲染图与读数 */
    if(lang!==prev){ location.reload(); }
  });
});

/* 语言优先级：上次选择（localStorage）> 系统语言 > 默认中文 */
var savedLang=storeGet(LANG_KEY);
if(savedLang==='en'||savedLang==='zh'){
  langTrigger.setAttribute('data-lang',savedLang);
  langItems.forEach(function(i){ i.classList.toggle('sel',i.getAttribute('data-lang')===savedLang); });
  applyLang();
}else{
  var userLang=(navigator.language||'zh').toLowerCase();
  var isChinese=userLang.indexOf('zh')===0;
  /* 默认中文，系统判断：如果是英文系统则自动切到英文 */
  if(isChinese===false){
    langTrigger.setAttribute('data-lang','en');
    applyLang();
  }
}
/* 初始化应用当前语言 */
applyLang();
/* 恢复风格后同步一次下拉显示值 */
if(savedTheme){ setTheme(savedTheme); }
