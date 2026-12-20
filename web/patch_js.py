p="web/index.html"
s=open(p,encoding="utf-8").read()
start=s.find('<script>')
end=s.find('</script>')
assert start!=-1 and end!=-1
old=s[start:end]
new="""<script>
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
themeItems.forEach(function(item){
  item.addEventListener('click',function(){
    var theme=item.getAttribute('data-theme');
    document.documentElement.setAttribute('data-theme',theme);
    themeTrigger.setAttribute('data-theme',theme);
    var key=document.documentElement.getAttribute('data-lang')==='zh'?'data-label-zh':'data-label-en';
    var label=item.getAttribute(key);
    if(label){themeTrigger.querySelector('.dd-value').textContent=label;}
    /* 高亮选中项 */
    themeItems.forEach(function(i){i.classList.remove('sel')});
    item.classList.add('sel');
    /* 关闭面板 */
    themePanel.classList.remove('open');
    themeTrigger.classList.remove('open');
  });
});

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
    item.querySelector('.dd-value').textContent=label;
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
    item.querySelector('.dd-value').textContent=label;
  });
}

/* 语言选项点击 */
langItems.forEach(function(item){
  item.addEventListener('click',function(){
    var lang=item.getAttribute('data-lang');
    langTrigger.setAttribute('data-lang',lang);
    /* 高亮选中项 */
    langItems.forEach(function(i){i.classList.remove('sel')});
    item.classList.add('sel');
    /* 应用语言 */
    applyLang();
    /* 关闭面板 */
    langPanel.classList.remove('open');
    langTrigger.classList.remove('open');
  });
});

/* 根据系统语言自动判断中文/英文 */
var userLang=navigator.language;
var isChinese=userLang==='zh'||userLang==='zh-CN'||userLang==='zh-TW';
/* 默认中文，系统判断：如果是英文系统则自动切到英文 */
if(isChinese===false){
  langTrigger.setAttribute('data-lang','en');
  applyLang();
}
/* 初始化应用当前语言 */
applyLang();
</script>"""
assert old in s, "old string not found"
s=s[:start]+new+s[end:]
open(p,"w",encoding="utf-8").write(s)
print("JS replaced")