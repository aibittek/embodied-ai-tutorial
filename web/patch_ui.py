p="web/index.html"
s=open(p,encoding="utf-8").read()
start=s.find('<div class="controls">')
end=s.find('<header class="hero">')
assert start!=-1 and end!=-1
old=s[start:end]
new="""<div class="controls">
    <div class="ctrl-group">
      <span class="ctrl-label" data-zh="风格" data-en="Theme">风格</span>
      <div class="dd-trigger" id="themeTrigger" data-theme="slate" data-label-zh="浅色" data-label-en="Light">
        <span class="dd-value" data-zh="浅色" data-en="Light">浅色</span>
        <span class="dd-arrow">▾</span>
      </div>
      <div class="dd-panel" id="themePanel">
        <div class="dd-item sel" data-theme="slate" data-label-zh="浅色" data-label-en="Light">浅色</div>
        <div class="dd-item" data-theme="midnight" data-label-zh="暗色" data-label-en="Dark">暗色</div>
        <div class="dd-item" data-theme="cyberpunk" data-label-zh="赛博" data-label-en="Cyber">赛博</div>
        <div class="dd-item" data-theme="aurora" data-label-zh="极光" data-label-en="Aurora">极光</div>
        <div class="dd-item" data-theme="terminal" data-label-zh="终端" data-label-en="Terminal">终端</div>
      </div>
    </div>
    <div class="ctrl-group">
      <span class="ctrl-label" data-zh="语言" data-en="Language">语言</span>
      <div class="dd-trigger" id="langTrigger" data-lang="zh" data-label-zh="中文" data-label-en="English">
        <span class="dd-value" data-zh="中文" data-en="English">中文</span>
        <span class="dd-arrow">▾</span>
      </div>
      <div class="dd-panel" id="langPanel">
        <div class="dd-item sel" data-lang="zh" data-label-zh="中文" data-label-en="Chinese">中文</div>
        <div class="dd-item" data-lang="en" data-label-zh="英文" data-label-en="English">English</div>
      </div>
    </div>
  </div>
</div>

"""
assert old in s, "old string not found"
s=s[:start]+new+s[end:]
open(p,"w",encoding="utf-8").write(s)
print("HTML replaced")