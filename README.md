# 李岩松 · 在线作品索引

把散落在各平台的成果收进同一张索引页：网页叙事、三维模型、生成式实验与方法记录。
点开卡片即可在站内浏览（iframe 内嵌），也可跳回原站。

> 线上地址：**https://li123-dog.github.io/portfolio-index/**
>
> 仓库：`li123-dog/portfolio-index`（public，GitHub Pages 从 `main` 分支根目录发布，推送即自动上线）

## 收录内容

| # | 作品 | 类型 | 原站 |
|---|---|---|---|
| 01 | 李岩松 · 作品集｜在骑楼巷陌与热带海岸之间画城市 | 网页 | https://workbuddy.link/p/dL49S2gb9BGmejxtsaQsne |
| 02 | 北港岛 · 海口东海岸的生态海岛慢生活 | 网页 | https://workbuddy.link/p/phOfCkhlopl6pfQFCb2szs |
| 03 | 高山村 · 动漫风三维模型 | 三维 | https://workbuddy.link/p/Jy34keLVbZW1ttmyQ1rWyG |
| 04 | 腾讯混元 3D · 场景分享 | 三维 | https://3d.hunyuan.tencent.com/share?shareId=77485e7b-393e-4bcd-bc04-d28c00737755&shareType=scene&version=v2 |
| 05 | 知天下 AI · 高斯泼溅三维重建模型 | 三维 | https://3d.explorerglobal.cn/model/rxm18ojx |
| 06 | 用 WorkBuddy 制作个人作品集网站 | 教程 | https://workbuddy.link/p/NIYn33Eeda0CrJ71SInrR9 |

## 文件结构

```
index.html          索引首页（卡片为静态 HTML，无 JS 也能显示）
viewer.html         内嵌浏览页，通过 ?w=<id> 载入对应作品
works.js            作品数据源（id / title / url），viewer 依赖它
assets/style.css    全部样式（深色落日渐变主题）
assets/og-cover.png 社交分享封面 1200×630
assets/favicon.svg  站点图标
make_og.py          重新生成封面的脚本（Pillow）
```

## 新增一个作品

1. 在 `works.js` 的 `WORKS` 数组里加一条 `{ id, title, short, url }`；
2. 在 `index.html` 的 `.grid` 里复制一张 `<article class="card">`，把 `data-kind`、`--a`、标题、描述、两个链接改成新的；
3. 推送到 `main`，GitHub Pages 会自动更新。

## 说明

- iframe 内嵌依赖对方站点不禁止跨域嵌套。若第三方平台（三维引擎、需登录内容）拒绝嵌入，`viewer.html` 会在 12 秒后提示，请改用「原站打开」。
- 本站只做索引与跳转，内容版权归各作品原页面所有。
- 本站为纯静态零依赖页面，无需构建。
