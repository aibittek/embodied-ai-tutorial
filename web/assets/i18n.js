/* 章节页双语切换：切换 #zh-root / #en-root 的显示，并同步 <title> */
(function(){
  function apply(){
    var lang = document.documentElement.getAttribute('data-lang') === 'en' ? 'en' : 'zh';
    var z = document.getElementById('zh-root');
    var e = document.getElementById('en-root');
    if(!z || !e) return;
    if(lang === 'en'){
      z.style.display = 'none';
      e.style.display = '';
      if(e.getAttribute('data-title')) document.title = e.getAttribute('data-title');
    }else{
      e.style.display = 'none';
      z.style.display = '';
      if(z.getAttribute('data-title')) document.title = z.getAttribute('data-title');
    }
  }
  document.querySelectorAll('.dd-item[data-lang]').forEach(function(item){
    item.addEventListener('click', function(){ setTimeout(apply, 0); });
  });
  try{
    new MutationObserver(apply).observe(document.documentElement, {attributes:true, attributeFilter:['data-lang']});
  }catch(_){}
  apply();
})();
