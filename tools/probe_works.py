# -*- coding: utf-8 -*-
"""探测 workbuddy 发布页的 bootstrap JSON，列出 artifact 清单与入口文件。"""
import json
import re
import sys
import urllib.request

NODES = {
    "portfolio": "dL49S2gb9BGmejxtsaQsne",
    "beigang": "phOfCkhlopl6pfQFCb2szs",
    "gaoshan": "Jy34keLVbZW1ttmyQ1rWyG",
    "guide": "NIYn33Eeda0CrJ71SInrR9",
}

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def bootstrap(node):
    html = get("https://workbuddy.link/p/%s" % node).decode("utf-8", "replace")
    i = html.find("__PUBLISH_BOOTSTRAP__")
    if i < 0:
        raise RuntimeError("no bootstrap")
    j = html.find("=", i) + 1
    rest = html[j:]
    # 找到 JSON 的结束位置：逐字符平衡括号
    depth = 0
    end = None
    for k, ch in enumerate(rest):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = k + 1
                break
    data = json.loads(rest[:end])
    base = re.search(r'"(https://workbuddy-space-static[^"]+/)"', html)
    return data, (base.group(1) if base else None)


def main():
    total = 0
    for slug, node in NODES.items():
        data, base = bootstrap(node)
        arts = data.get("artifact", {}).get("artifacts", [])
        print("=== %s (%s)" % (slug, node))
        print("base:", base)
        print("artifacts:", len(arts))
        for a in arts[:8]:
            print("   ", a)
        entry = None
        for a in arts:
            if a.get("path", "").endswith("index.html"):
                entry = a
        print("entry:", entry)
        print("keys:", list(data.keys()))
        total += len(arts)
        sys.stdout.flush()
    print("total artifacts:", total)


if __name__ == "__main__":
    main()
