# 维护说明

这是 Yibo Dong 的个人主页 <https://yibodong.tech>，用 Jekyll 构建。推送到 `main` 后，GitHub Actions 会自动发布，几分钟内生效。

仓库原本使用 al-folio 主题，2026 年 12 月换成了自制的「森林小路」设计。旧主题的文件仍在仓库里，但不再发布。**页面只由下面列出的文件生成。**

## 想改什么，改哪里

| 内容                                           | 文件                                                 |
| ---------------------------------------------- | ---------------------------------------------------- |
| 论文和项目（首页、CV、`/proj/…` 页面共用）     | `_proj/<名字>.md`，一篇一个文件                      |
| News（首页显示前 8 条，`/news/` 显示全部）     | `_data/news.yml`，新的写在最前面                     |
| 教育、奖项、报告、教学、服务、语言             | `_data/cv.yml`，新的写在最前面                       |
| 首页自我介绍                                   | `_pages/about.md`                                    |
| 邮箱、Scholar、GitHub 等链接                   | `_data/home.json`；CV 顶部的在 `_layouts/trail-cv.html` |
| 山坡上的三块路牌（SJTU、ECNU、NUS）            | `_layouts/trail-home.html` 里的 `#trail`             |
| 样式、夜间配色                                 | `assets/trail/site.css`，夜间部分在文件末尾          |
| 首页游戏和山坡画面                             | `assets/trail/game.js`                               |
| 浏览器标签图标（猫头鹰）                       | `assets/trail/icon.svg`，改后同步更新 `assets/trail/icon-180.png` 和 `favicon.ico` |
| 旧网址跳转                                     | `_data/redirects.yml`                                |

改这些不会有效果（旧主题遗留）：`_bibliography/papers.bib`、`assets/json/resume.json`、`_news/`、`_posts/`、`_projects/`、`_data/socials.yml`，以及 `_layouts` 和 `_includes` 里的 `.liquid` 文件。

## 加一篇论文

1. 新建 `_proj/<名字>.md`。文件名就是网址，区分大小写：`IPR.md` 对应 `/proj/IPR/`。

   ```yaml
   ---
   title: "论文标题"
   venue: "ICSE 2027" # 路牌上的简称
   venue_full: "49th International Conference on Software Engineering"
   date: 2026-12-19 12:00:00 +0800 # 接收日期，决定排序
   authors: ["Yifan Zhang*", "Yibo Dong*", "Manuel Rigger†"] # * 共同一作，† 通讯作者
   summary: "一句话简介，没有就留空字符串"
   to_appear: true # 论文公开后删掉这一行
   links:
     - { name: PDF, url: "/assets/pdf/XXX.pdf" }
   bibtex: |
     @inproceedings{...}
   ---

   ## Abstract

   摘要正文
   ```

2. 画封面 `assets/trail/cover/<名字>.svg`（见下文），再生成夜间版。两张缺一不可。
3. 在 `_data/news.yml` 最前面加一条。

可选字段：`figure`、`figure_alt`、`figure_caption` 会在项目页顶部放一张通栏大图，参考 `IPR.md`。大图要放在 `assets/trail/fig/`，同名的夜间版放在 `assets/trail/fig/night/`。

没有论文的项目写 `kind: project`，用 `people` 和 `period` 代替 `authors` 和 `venue_full`，参考 `SplitC.md`。它只出现在首页的 Other projects 里。

论文公开后：删掉 `to_appear`，补上 `links` 和 `## Abstract`。

## 画插画

- 封面尺寸是 640×300，扁平插画风格，画论文的核心想法。左上角会被会议路牌盖住，别放重要内容。
- 绘图脚本在 `_tools/`：`paper_covers.py`、`project_covers.py`、`ipr_art.py`、`langur_art.py`。新封面照着它们的写法加。
- 改完任何一张图都要运行 `python3 _tools/night_covers.py`，重新生成全部夜间版。
- `ipr_art.py` 需要 `fonttools`，运行方式：`python3 _tools/ipr_art.py _tools/fonts/Gabarito.ttf`。SVG 里的文字必须转成路径，否则字体会不对。

## 预览和检查

```bash
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 # 不设会报 "invalid byte sequence in US-ASCII"
bundle exec jekyll serve                   # http://127.0.0.1:4000

JEKYLL_ENV=production bundle exec jekyll build           # 和线上相同的构建，约 1 秒
python3 _tools/check_links.py _site                      # 站内链接，区分大小写
node _tools/test_game.js assets/trail/game.js 1280 850   # 改过游戏才需要
```

发布时也会跑链接检查，有坏链接就停止发布，线上保持原样。

页面改动要在电脑和手机宽度下各看一遍，白天和夜间都要看。改了 CV 再看一下打印效果：白底，两页左右。

## 约定

- 事实以论文 PDF、会议或实验室官网为准。作者顺序、共同一作、通讯作者查不到就问，不要猜。
- 自我介绍用 Yibo 自己的说法："making the software world more reliable through testing and formal verification"。
- 措辞简洁，同一件事不在页面上重复说。
- 网址变动时，在 `_data/redirects.yml` 里加上旧网址。
- macOS 不区分文件名大小写，GitHub Pages 区分。链接的大小写要和文件名完全一致。
- 推送到 `main` 就是公开发布，推送前先让 Yibo 确认。
