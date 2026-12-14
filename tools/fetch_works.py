# -*- coding: utf-8 -*-
"""把 workbuddy 发布页整站镜像到 works/<slug>/。"""
import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

NODES = {
    "portfolio": "dL49S2gb9BGmejxtsaQsne",
    "beigang": "phOfCkhlopl6pfQFCb2szs",
    "gaoshan": "Jy34keLVbZW1ttmyQ1rWyG",
    "guide": "NIYn33Eeda0CrJ71SInrR9",
}

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get(url, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def bootstrap(node):
    html = get("https://workbuddy.link/p/%s" % node).decode("utf-8", "replace")
    i = html.find("__PUBLISH_BOOTSTRAP__")
    if i < 0:
        raise RuntimeError("no bootstrap for %s" % node)
    rest = html[html.find("=", i) + 1:]
    depth, end = 0, None
    for k, ch in enumerate(rest):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = k + 1
                break
    data = json.loads(rest[:end])
    m = re.search(r'"(https://workbuddy-space-static[^"]+/)"', html)
    return data, m.group(1)


def strip_inject(path):
    with open(path, "rb") as f:
        raw = f.read()
    txt = raw.decode("utf-8", "replace")
    before = len(txt)
    # 去掉引用 inject.js 的 script 标签（含属性顺序变化的写法）
    txt = re.sub(r'<script[^>]*src="[^"]*inject\.js"[^>]*>\s*</script>\s*', "", txt, flags=re.I)
    changed = len(txt) != before
    with open(path, "wb") as f:
        f.write(txt.encode("utf-8"))
    return changed


def main():
    grand = 0
    for slug, node in NODES.items():
        data, base = bootstrap(node)
        arts = [a["path"] for a in data["artifact"]["artifacts"]]
        dest = os.path.join(ROOT, "works", slug)
        os.makedirs(dest, exist_ok=True)

        def fetch(p):
            out = os.path.join(dest, p.replace("/", os.sep))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            try:
                blob = get(base + p)
                with open(out, "wb") as f:
                    f.write(blob)
                return p, len(blob), None
            except Exception as e:  # noqa: BLE001
                return p, 0, str(e)

        size = 0
        with ThreadPoolExecutor(max_workers=8) as ex:
            for p, n, err in ex.map(fetch, arts):
                if err:
                    print("  [FAIL] %s -> %s" % (p, err))
                size += n
        idx = os.path.join(dest, "index.html")
        if os.path.exists(idx):
            if strip_inject(idx):
                print("  stripped inject.js in %s" % slug)
        print("%-10s files=%2d  %.2f MB" % (slug, len(arts), size / 1048576.0))
        grand += size
        sys.stdout.flush()
    print("TOTAL %.2f MB" % (grand / 1048576.0))


if __name__ == "__main__":
    main()
