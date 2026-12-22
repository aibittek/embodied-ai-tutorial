# -*- coding: utf-8 -*-
"""把 tools/content/*.json 里的中文文本翻译成英文，输出 tools/content_en/*.json。

- 只翻译含中文的字符串（公式、参数键、数值、英文单词原样保留）
- 结构化键（slug/no/code/k/fx/step/e 等）不翻译
- steps/blocks 的字典键翻译后同步改写 hi 里的引用
- 结果缓存在 tools/.tr_cache.json，重复运行不重翻
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "tools" / "content"
DST = ROOT / "tools" / "content_en"
CACHE = ROOT / "tools" / ".tr_cache.json"

CJK = re.compile(r"[\u4e00-\u9fff]")
SKIP_KEYS = {"slug", "no", "code", "dir", "k", "fx", "step", "e", "xr", "yr", "mode", "lang", "p", "t1", "t2", "to1", "to2"}

cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}


def api_batch(texts):
    """clients5 端点支持一次请求带多个 q，返回等长数组。"""
    url = ("https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=zh-CN&tl=en&"
           + "&".join("q=" + urllib.parse.quote(t) for t in texts))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(4):
        try:
            raw = urllib.request.urlopen(req, timeout=25).read().decode("utf-8")
            out = json.loads(raw)
            if isinstance(out, list) and len(out) == len(texts):
                return out
        except Exception:
            pass
        time.sleep(1.5 * (attempt + 1))
    return None


def translate_batch(texts, batch=25):
    todo = [t for t in texts if t not in cache]
    print("to translate:", len(todo), "of", len(texts))
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        out = api_batch(chunk)
        if out is None:
            for t in chunk:
                single = api_batch([t])
                cache[t] = single[0] if single else t
        else:
            for t, r in zip(chunk, out):
                cache[t] = r if isinstance(r, str) and r else t
        if (i // batch) % 5 == 0:
            CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
            print("  done", min(i + batch, len(todo)), "/", len(todo), flush=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    return [cache.get(t, t) for t in texts]


class Collector:
    def __init__(self):
        self.order = []          # 需要翻译的字符串（按出现顺序）
        self.seen = {}

    def add(self, s):
        if isinstance(s, str) and CJK.search(s):
            if s not in self.seen:
                self.seen[s] = len(self.order)
                self.order.append(s)
            return True
        return False


def collect(obj, col):
    """遍历收集所有含中文的字符串。"""
    if isinstance(obj, str):
        col.add(obj)
    elif isinstance(obj, list):
        for x in obj:
            collect(x, col)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_KEYS:
                continue
            if isinstance(k, str) and CJK.search(k):
                col.add(k)
            collect(v, col)


def rebuild(obj, tr):
    """按翻译结果重建结构（保持键顺序）。"""
    if isinstance(obj, str):
        if CJK.search(obj):
            return tr.get(obj, obj)
        return obj
    if isinstance(obj, list):
        return [rebuild(x, tr) for x in obj]
    if isinstance(obj, dict):
        # steps / blocks 里的 d + hi 需要键映射
        if "d" in obj and isinstance(obj["d"], dict) and "hi" in obj:
            d = obj["d"]
            newd, kmap = {}, {}
            for k, v in d.items():
                nk = tr.get(k, k) if (isinstance(k, str) and CJK.search(k)) else k
                kmap[k] = nk
                newd[nk] = rebuild(v, tr)
            out = {}
            for k, v in obj.items():
                if k == "d":
                    out[k] = newd
                elif k == "hi":
                    out[k] = [kmap.get(h, h) for h in v]
                elif k in SKIP_KEYS:
                    out[k] = v
                else:
                    out[k] = rebuild(v, tr)
            return out
        out = {}
        for k, v in obj.items():
            if k in SKIP_KEYS:
                out[k] = v
                continue
            nk = tr.get(k, k) if (isinstance(k, str) and CJK.search(k)) else k
            out[nk] = rebuild(v, tr)
        return out
    return obj


def main():
    DST.mkdir(exist_ok=True)
    files = sorted(SRC.glob("*.json"))
    cols = {}
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        col = Collector()
        for ch in data["chapters"]:
            collect(ch, col)
        cols[f.name] = col
    # 合并去重后统一翻译
    texts, seen = [], set()
    for c in cols.values():
        for t in c.order:
            if t not in seen:
                seen.add(t)
                texts.append(t)
    print("unique strings:", len(texts))
    res = translate_batch(texts)
    tr = dict(zip(texts, res))
    # 收集 SKIP_KEYS 下遗漏的中文字符串（如 step 里 key="p" 的值）
    extra = []
    def scan(o):
        if isinstance(o, str):
            if CJK.search(o) and o not in cache:
                extra.append(o)
        elif isinstance(o, list):
            for x in o:
                scan(x)
        elif isinstance(o, dict):
            for v in o.values():
                scan(v)
    for f in files:
        scan(json.loads(f.read_text(encoding="utf-8")))
    extra = list(dict.fromkeys(extra))
    if extra:
        print("extra strings:", len(extra))
        res2 = translate_batch(extra)
        tr.update(dict(zip(extra, res2)))
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        en = {"course": dict(data["course"]), "chapters": []}
        for ch in data["chapters"]:
            en["chapters"].append(rebuild(ch, tr))
        (DST / f.name).write_text(json.dumps(en, ensure_ascii=False, indent=1), encoding="utf-8")
        print("written", f.name, len(en["chapters"]))


if __name__ == "__main__":
    main()
