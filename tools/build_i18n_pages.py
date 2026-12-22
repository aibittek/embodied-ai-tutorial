# -*- coding: utf-8 -*-
"""生成 web/assets/i18n-pages.js：内嵌 __EN_MISC（零散界面中文表）+ data-i 替换 + 文本节点替换。
用法：python tools/build_i18n_pages.py
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
misc = json.loads((ROOT / "tools" / "hand_misc_en.json").read_text(encoding="utf-8"))
JS = r"""/* 手写章节页的英文切换（由 tools/build_i18n_pages.py 生成，请勿手改）
   1) 按 data-i 索引替换静态文本块（window.__EN_TXT）
   2) 按 __EN_MISC 精确匹配替换零散文本节点：代码注释 .cm、字符串 .st、滑块标签 .ctrl、按钮等
   3) 同步标题；切换语言后 site.js 会重载页面，内联脚本里的 T() 按新语言重绘 */
(function(){
  var MISC = __MISC__;
  function apply(lang){
    var map = window.__EN_TXT || {};
    document.querySelectorAll('[data-i]').forEach(function(el){
      var i = el.getAttribute('data-i');
      if(!(i in map)) return;
      if(lang === 'en'){
        if(el.getAttribute('data-zh-html') === null) el.setAttribute('data-zh-html', el.innerHTML);
        el.innerHTML = map[i];
      }else{
        var zh = el.getAttribute('data-zh-html');
        if(zh !== null) el.innerHTML = zh;
      }
    });
    if(lang === 'en' && document.createTreeWalker && document.body){
      var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false), n;
      while((n = w.nextNode())){
        var p = n.parentNode; if(!p) continue;
        var tag = p.nodeName;
        if(tag === 'SCRIPT' || tag === 'STYLE' || tag === 'TITLE') continue;
        if(p.closest && p.closest('[data-i]')) continue;
        var raw = n.nodeValue || '';
        var key = raw.trim();
        if(!key || !Object.prototype.hasOwnProperty.call(MISC, key)) continue;
        var lead = raw.match(/^\s*/)[0], trail = raw.match(/\s*$/)[0];
        n.nodeValue = lead + MISC[key] + trail;
      }
    }
    if(lang === 'en' && window.__EN_TITLE) document.title = window.__EN_TITLE;
    else if(lang !== 'en' && window.__ZH_TITLE) document.title = window.__ZH_TITLE;
  }
  function current(){ return document.documentElement.getAttribute('data-lang') === 'en' ? 'en' : 'zh'; }
  document.querySelectorAll('.dd-item[data-lang]').forEach(function(item){
    item.addEventListener('click', function(){ setTimeout(function(){ apply(current()); }, 0); });
  });
  try{ new MutationObserver(function(){ apply(current()); }).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']}); }catch(_){}
  apply(current());
})();
"""
out = JS.replace("__MISC__", json.dumps(misc, ensure_ascii=False, indent=0))
(ROOT / "web" / "assets" / "i18n-pages.js").write_text(out, encoding="utf-8")
print("i18n-pages.js rebuilt, misc entries:", len(misc), "bytes:", len(out))
