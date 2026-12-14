# 李岩松 · 在线作品索引

把散落在各平台的成果收进同一张索引页：网页叙事、三维模型、生成式实验与方法记录。
**前 4 个作品已整站镜像进本仓库**，原链接失效也能正常浏览。

> 线上地址：**https://li123-dog.github.io/portfolio-index/**
>
> 仓库：`li123-dog/portfolio-index`（public，GitHub Pages 从 `main` 分支根目录发布，推送即自动上线）

## 收录内容

| # | 作品 | 类型 | 站内地址 | 原站 |
|---|---|---|---|---|
| 01 | 李岩松 · 作品集｜在骑楼巷陌与热带海岸之间画城市 | 网页 | `works/portfolio/` | https://workbuddy.link/p/dL49S2gb9BGmejxtsaQsne |
| 02 | 北港岛 · 海口东海岸的生态海岛慢生活 | 网页 | `works/beigang/` | https://workbuddy.link/p/phOfCkhlopl6pfQFCb2szs |
| 03 | 高山村 · 动漫风三维模型 | 三维 | `works/gaoshan/` | https://workbuddy.link/p/Jy34keLVbZW1ttmyQ1rWyG |
| 04 | 腾讯混元 3D · 场景分享 | 第三方 3D | —（新窗口） | https://3d.hunyuan.tencent.com/share?shareId=77485e7b-393e-4bcd-bc04-d28c00737755&shareType=scene&version=v2 |
| 05 | 知天下 AI · 高斯泼溅三维重建模型 | 第三方 3D | —（内嵌） | https://3d.explorerglobal.cn/model/rxm18ojx |
| 06 | 用 WorkBuddy 制作个人作品集网站 | 对话分享 | —（新窗口） | https://workbuddy.link/p/NIYn33Eeda0CrJ71SInrR9 |

## 文件结构

```
index.html            索引首页（卡片为静态 HTML，无 JS 也能显示）
viewer.html           内嵌浏览页，通过 ?w=<id> 载入对应作品
works.js              作品数据源（id / title / local / remote / embed）
works/<slug>/         镜像下来的作品整站（入口 index.html，含 assets 图片）
404.html              GitHub Pages 的 404 回落页（返回索引用绝对路径）
assets/style.css      索引站样式（深色落日渐变主题）
assets/og-cover.png   社交分享封面 1200×630
tools/fetch_works.py  重新镜像指定 nodeId 的发布页（读 __PUBLISH_BOOTSTRAP__ 拉全部 artifact）
tools/probe_works.py  只列出某发布页的 artifact 清单
tools/make_og.py      重新生成分享封面（Pillow）
```

## 镜像是怎么做的

1. `curl https://workbuddy.link/p/<nodeId>` 拿到壳页面；
2. 从源码里的 `window.__PUBLISH_BOOTSTRAP__` JSON 解析出 artifact 清单与静态基址
   `https://workbuddy-space-static.codebuddy.work/page/<nodeId>/<ver>/`；
3. 逐个下载 artifact（含 `assets/*.jpg`）到 `works/<slug>/`，保持原相对路径；
4. 删掉 `<script src=".../page_comm/inject.js">`——它带 `window.self===window.top` 判定，在 Pages 顶层会弹出「安全限制」遮罩。

> 页面更新后重跑 `python tools/fetch_works.py` 即可刷新镜像；`guide` 页是对话型分享（依赖 `/page/page_comm/conversation/` 运行时，需登录鉴权），不适合镜像，保留外链。

## 新增一个作品

1. 在 `works.js` 的 `WORKS` 里加一条 `{ id, title, short, local, remote, embed }`；
2. 在 `index.html` 的 `.grid` 里复制一张 `<article class="card">`，改 `data-kind`、`--a`、标题描述与两个链接；
3. 推送到 `main`，GitHub Pages 自动更新。

## 说明

- 镜像页与原站同源托管，`viewer.html` 内嵌不再受对方 iframe 策略影响；第三方页面（04–06）仍可能限制嵌入，`viewer.html` 12 秒后会提示改用「原站打开」。
- 三维内容需要浏览器开启 WebGL，建议 Chrome / Edge / Safari 最新版。
- 本站只做索引与镜像，内容版权归各作品原页面所有。
