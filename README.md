<div align="center">
  <img src="assets/logo.svg" alt="设计笔记 · Design Notes Logo" width="360">
  <h1>设计笔记 · Design Notes</h1>
  <p>把创意文案、生图提示词、视觉预览和可运行源码按同一条设计链路归档，方便对照、复现和交接。</p>
  <p>
    <img alt="Markdown" src="https://img.shields.io/badge/Markdown-文案与提示词-1b2433?style=flat-square">
    <img alt="Prompt Design" src="https://img.shields.io/badge/Prompt%20Design-四幅暮屿插画-c47a4a?style=flat-square">
    <img alt="HTML/CSS Preview" src="https://img.shields.io/badge/HTML%2FCSS-静态预览-1d4d78?style=flat-square">
    <img alt="Design Archive" src="https://img.shields.io/badge/Archive-ZIP%20%2B%20PNG-3d5a4c?style=flat-square">
    <img alt="WebP" src="https://img.shields.io/badge/WebP-站点插画-5b4b8a?style=flat-square">
    <img alt="No backend" src="https://img.shields.io/badge/Runtime-本地静态文件-0b1a30?style=flat-square">
  </p>
  <p>
    <a href="docs/PRD.md">产品需求与归档规范</a>
    ·
    <a href="CHANGELOG.md">版本日志</a>
    ·
    <a href="网站文案.md">暮屿文案</a>
    ·
    <a href="image-prompts.md">插画提示词</a>
  </p>
</div>

本仓库是设计知识库，保存两条已完成的视觉案例：

- **暮屿 · 让灵感靠岸**：完整链路，含文案、四组提示词、原始占位站 ZIP、成品静态站 ZIP，以及桌面 / 手机 / 长页预览。
- **Halden Peaks**：五张已归档画面（建筑外景、室内、夜景及对应移动端）。完整工程在 [halden-peaks](https://github.com/yuezehan49-dot/halden-peaks)。

成品暮屿站点也可在 [personal-website](https://github.com/yuezehan49-dot/personal-website) 单独打开。本仓库中的 `muyu-site.zip` 保存的是归档当时的静态快照。

---

## 项目截图

以下画面均来自仓库内真实预览，或由本仓库 ZIP 解压后的 HTML 在本地渲染截取。

### 暮屿成品 · 本地渲染

解压 `muyu-site.zip` 后，用静态服务器打开 `personal-website/` 得到的桌面首屏与手机首屏。

![暮屿成品桌面首屏](assets/muyu-desktop.png)

| 暮屿成品 · 手机首屏 | 原始占位站 · 桌面首屏 |
| --- | --- |
| ![暮屿成品手机首屏](assets/muyu-mobile.png) | ![原始占位站桌面首屏](assets/original-desktop.png) |

![暮屿成品长页](assets/muyu-full-page.png)

### 仓库内已归档预览

| 暮屿桌面稿 | 暮屿手机稿 | 暮屿长页 |
| --- | --- | --- |
| ![暮屿桌面预览](previews/desktop.png) | ![暮屿手机预览](previews/mobile.png) | ![暮屿长页预览](previews/full-page.png) |

| Halden Peaks 日景桌面 | Halden Peaks 日景手机 | Halden Peaks 室内 |
| --- | --- | --- |
| ![Halden Peaks 日景桌面](halden-peaks/hero-desktop.png) | ![Halden Peaks 日景手机](halden-peaks/hero-mobile.png) | ![Halden Peaks 室内](halden-peaks/residence.png) |

| Halden Peaks 夜景桌面 | Halden Peaks 夜景手机 |
| --- | --- |
| ![Halden Peaks 夜景桌面](halden-peaks/night.png) | ![Halden Peaks 夜景手机](halden-peaks/night-mobile.png) |

---

## 安装方式

本仓库以文件归档为主，浏览文案和图片只需 Git。要跑通暮屿 HTML 预览，另外需要 `unzip` 与 Python 3。无需 npm，也没有后端服务。

### 1. 克隆仓库

```sh
git clone https://github.com/yuezehan49-dot/design-notes.git
cd design-notes
```

### 2. 直接阅读归档文件

```sh
# 文案、提示词、规范
less 网站文案.md
less image-prompts.md
less docs/PRD.md

# 已归档 PNG 预览
ls previews halden-peaks assets
```

在 GitHub 网页上也可以直接打开上述 Markdown 与图片。

### 3. 本地预览暮屿成品站

```sh
unzip -t muyu-site.zip
unzip muyu-site.zip -d preview-muyu
python3 -m http.server 8080 --bind 127.0.0.1 --directory preview-muyu/personal-website
```

浏览器访问 <http://127.0.0.1:8080/>。核对首页灯塔、作品区「听潮 / 落日色卡 / 连星图」、岛屿手记和关于暮屿。按 `Ctrl+C` 停止服务。

### 4. 对照原始占位站

原始包与成品包都包含 `personal-website/` 子目录，请解压到不同位置。

```sh
unzip -t original-site.zip
unzip original-site.zip -d preview-original
python3 -m http.server 8081 --bind 127.0.0.1 --directory preview-original/personal-website
```

访问 <http://127.0.0.1:8081/>，可以看到早期「你的名字 · 个人网站」占位稿：关于我、项目、技能、联系。

### 5. 检索提示词与文案

```sh
# 按插画文件名定位提示词
grep -n "^## " image-prompts.md

# 检索构图约束，例如左侧留白
grep -n "left 42%" image-prompts.md

# 检索站点文案
grep -n "让灵感靠岸" 网站文案.md
grep -n "听潮" 网站文案.md
```

### 6. 从成品包取出插画源文件

```sh
unzip -l muyu-site.zip
unzip -j muyu-site.zip "personal-website/assets/*.webp" -d /tmp/muyu-webp
```

`assets/muyu-illustrations/` 中的四张 WebP 是同一批成品插画的展示副本，便于在 README 里直接对照提示词。

---

## 功能排期

对照当前仓库文件，区分已经归档的内容和后续才需要补的内容。

| 状态 | 项目 | 仓库依据 |
| --- | --- | --- |
| Done | 暮屿站点文案、画面说明、配色表 | [`网站文案.md`](网站文案.md) |
| Done | 四幅暮屿插画的完整生图提示词 | [`image-prompts.md`](image-prompts.md) |
| Done | 原始占位站 HTML / CSS / JS 快照 | [`original-site.zip`](original-site.zip) |
| Done | 暮屿成品静态站，含 WebP、字体子集、SVG 标志 | [`muyu-site.zip`](muyu-site.zip) |
| Done | 暮屿桌面、手机、长页 PNG 预览 | [`previews/`](previews/) |
| Done | Halden Peaks 五张多光线 / 多端画面 | [`halden-peaks/`](halden-peaks/) |
| Done | 本地解压预览、提示词检索、归档校验命令 | 本文「安装方式」「测试方式」 |
| Done | 设计知识库 PRD 与归档字段约定 | [`docs/PRD.md`](docs/PRD.md) |
| Todo | 为 Halden Peaks 补齐与暮屿同级的文案和提示词 | 本仓库目前只有 PNG |
| Todo | 把 Halden Peaks 可运行源码以 ZIP 形式收入本仓库 | 源码目前只在独立仓库 |
| Todo | 每次站点更新时追加同尺寸截图与变更原因 | [`CHANGELOG.md`](CHANGELOG.md) 仍只有文档记录 |
| Todo | 自动截图对比、在线生图任务、在线编辑器 | 当前仓库未提供这些运行时能力 |

---

## 生成结果示例

下面两组对照都取自仓库现有文件：先读提示词或文案，再看对应成品。

### 示例 A · `hero.webp` 灯塔首屏

**提示词要点**（全文见 [`image-prompts.md`](image-prompts.md) 的 `hero.webp` 一节）：

- 用途：网站全宽插画，画面内无文字、无 UI。
- 构图：右侧岩壁上的象牙色灯塔与小屋，暖色灯火；左侧约 42% 保持低对比夜空与海面，留给标题。
- 灯塔位置约在画面宽度 78%、高度 30%；落日约在宽度 62%。
- 风格：手绘动画背景、水粉质感；禁止摄影、3D、描边字、水印和人物。

**对应文案**（[`网站文案.md`](网站文案.md)）：

> 让灵感靠岸。  
> 这里是暮屿，一座用设计与代码搭起的小岛。  
> 听一阵海浪，收藏一抹晚霞，画出自己的星座。

画面说明要求标题放在左侧深蓝天空，右侧让灯塔和日落成为焦点，句号使用暖橙 `#FFB37E`。

**生成插画：**

![hero.webp 灯塔暮色插画](assets/muyu-illustrations/hero.webp)

**落入页面后的成品：**

![暮屿桌面成品使用 hero.webp](assets/muyu-desktop.png)

验收时先看左侧「让灵感靠岸」是否清楚，再看手机裁切后右下角灯塔是否仍在画面里。

### 示例 B · 作品封面三连

| 提示词文件 | 站点用途 | 生成插画 |
| --- | --- | --- |
| `tide.webp` | 「听潮」封面，左侧留白，右侧橙帆 | ![tide.webp](assets/muyu-illustrations/tide.webp) |
| `sunset.webp` | 「落日色卡」封面，3∶2 横图 | ![sunset.webp](assets/muyu-illustrations/sunset.webp) |
| `stars.webp` | 「连星图」封面与关于区背景 | ![stars.webp](assets/muyu-illustrations/stars.webp) |

成品页把这三张图放进作品卡，并分别标注「声音」「色彩」「互动」：

![暮屿长页中的三件作品与手记](assets/muyu-full-page.png)

### 示例 C · Halden Peaks 同一主体的光线与画幅

本仓库没有 Halden Peaks 的提示词原文，只保存画面结果。对照时看同一栋塔楼在日景、室内、夜景，以及桌面 / 手机裁切中的位置是否稳定。

| 日景外立面 | 室内 Residence | 夜景 Summit |
| --- | --- | --- |
| ![日景](halden-peaks/hero-desktop.png) | ![室内](halden-peaks/residence.png) | ![夜景](halden-peaks/night.png) |

---

## 核心流程

暮屿案例按「创意文案 → 图片提示词 → 视觉预览 → 源码归档」交接。Halden Peaks 目前停在视觉预览归档。

```mermaid
flowchart LR
  A[创意文案<br/>网站文案.md] --> B[图片提示词<br/>image-prompts.md]
  B --> C[生成插画<br/>WebP 入站点 assets]
  C --> D[视觉预览<br/>previews/*.png]
  D --> E[源码归档<br/>original-site.zip / muyu-site.zip]
  E --> F[本地静态预览<br/>python3 -m http.server]
  G[Halden Peaks 画面] --> H[halden-peaks/*.png]
```

分步说明：

1. **创意文案**  
   在 [`网站文案.md`](网站文案.md) 写清首屏标题、导语、导航、三件作品、三则手记、关于段落，以及背景色、标题色、强调色、辅助文字色。

2. **图片提示词**  
   在 [`image-prompts.md`](image-prompts.md) 按目标文件名写 `hero.webp`、`tide.webp`、`sunset.webp`、`stars.webp`。每条提示词同时约束用途、画幅、主体位置、左侧留白和禁止项。

3. **视觉预览**  
   插画进入站点后，保存桌面、手机和长页 PNG。先看文字是否压在留白区，再看窄屏是否裁掉主体。

4. **源码归档**  
   早期占位站收入 `original-site.zip`，可运行成品收入 `muyu-site.zip`。之后若独立仓库继续改版，历史 ZIP 仍保持归档当时的内容。

5. **本地复现**  
   解压 ZIP，用 Python 静态服务器打开，按文案与预览图逐项核对。

---

## 技术栈

| 模块 | 实际使用的格式与工具 | 在本仓库中的位置 |
| --- | --- | --- |
| 文案与规范 | Markdown | `网站文案.md`、`image-prompts.md`、`docs/PRD.md`、`README.md` |
| 提示词设计 | 英文 imagegen 提示词，按输出文件名分节 | `image-prompts.md` |
| 插画交付 | WebP；`hero` / `tide` / `stars` 为 2∶1，`sunset` 为 3∶2 | `muyu-site.zip` 内 `personal-website/assets/`，展示副本在 `assets/muyu-illustrations/` |
| 页面预览 | 静态 HTML、CSS、JavaScript | 两个 ZIP 内的 `personal-website/` |
| 成品交互 | 原生 DOM、Web Audio 噪声合成、Canvas 2D、Clipboard API | `muyu-site.zip` 内 `script.js` |
| 字体 | `Muyu Serif` 子集 `muyu-serif.woff2`，许可文本 `OFL.txt` | `muyu-site.zip` |
| 设计预览图 | PNG 截图 | `previews/`、`halden-peaks/`、`assets/*.png` |
| 源码快照 | ZIP | `original-site.zip`、`muyu-site.zip` |
| 本地运行 | Python 3 `http.server`，可选 Chrome 无头截图 | 见「安装方式」「测试方式」 |
| 品牌识别 | SVG Logo，字色随 `prefers-color-scheme` 切换 | `assets/logo.svg` |

生图工具链约定（来自现有提示词文件）：使用内置 imagegen 生成原创插画，再于本地转为 WebP，文件名保持 `hero.webp`、`tide.webp`、`sunset.webp`、`stars.webp`。本仓库保存提示词与成品，不提供在线生图接口。

---

## 项目结构

```text
design-notes/
├── README.md                      # 本说明：截图、安装、排期、示例、流程、接口与测试
├── CHANGELOG.md                   # 文档与归档变更记录
├── 网站文案.md                    # 暮屿站点文案、画面说明、配色与后续编辑指引
├── image-prompts.md               # 四幅暮屿插画的完整提示词，按 WebP 文件名分节
├── original-site.zip              # 早期占位个人站：index.html / style.css / script.js
├── muyu-site.zip                  # 暮屿成品静态站，含插画、字体、标志与脚本
├── docs/
│   ├── PRD.md                     # 设计知识库产品需求与归档规范
│   └── logo.svg                   # 早期文档用笔记本图标
├── assets/
│   ├── logo.svg                   # 本 README 顶部 Logo，兼容浅色 / 深色背景
│   ├── muyu-desktop.png           # 解压成品站后本地渲染的桌面首屏
│   ├── muyu-mobile.png            # 解压成品站后本地渲染的手机首屏
│   ├── muyu-full-page.png         # 解压成品站后本地渲染的长页
│   ├── original-desktop.png       # 解压原始占位站后本地渲染的桌面首屏
│   └── muyu-illustrations/        # 从成品 ZIP 取出的四张 WebP 展示副本
│       ├── hero.webp
│       ├── tide.webp
│       ├── sunset.webp
│       └── stars.webp
├── previews/
│   ├── desktop.png                # 归档时的暮屿桌面预览
│   ├── mobile.png                 # 归档时的暮屿手机预览
│   └── full-page.png              # 归档时的暮屿长页预览
├── halden-peaks/
│   ├── hero-desktop.png           # 日景外立面 · 桌面
│   ├── hero-mobile.png            # 日景外立面 · 手机
│   ├── residence.png              # 室内空间
│   ├── night.png                  # 夜景 · 桌面
│   └── night-mobile.png           # 夜景 · 手机
├── scripts/
│   └── check-archive.py           # 检查必备文件、PNG、ZIP 成员与相对链接
└── .gitignore
```

`网站文案.md`、`image-prompts.md`、两个 ZIP、`previews/` 与 `halden-peaks/` 保持最初归档内容。文档与展示素材放在 `assets/`、`docs/`、`scripts/`。

---

## 接口方式

本仓库通过文件路径交接，没有 HTTP API。复用时按下面的约定读取或复制。

### 内容组织

| 层级 | 约定 |
| --- | --- |
| 一个案例一组主文件 | 暮屿：文案 + 提示词 + 双 ZIP + `previews/`；Halden Peaks：仅 `halden-peaks/*.png` |
| 预览图文件名 | 桌面 `*-desktop.png` 或 `desktop.png`，手机 `*-mobile.png` 或 `mobile.png`，长页 `full-page.png` |
| 源码快照 | ZIP 根下固定为 `personal-website/`，入口是该目录中的 `index.html` |
| 插画文件名 | 与提示词二级标题一致：`hero.webp`、`tide.webp`、`sunset.webp`、`stars.webp` |

### 提示词模板字段

[`image-prompts.md`](image-prompts.md) 每条提示词实际包含这些字段，新增插画时按同样顺序写：

1. **二级标题**：输出文件名，例如 `## hero.webp`。
2. **Use case**：如 `illustration-story`。
3. **Asset type**：画幅、是否允许文字 / UI。`hero` / `tide` / `stars` 写明 very wide 2:1；`sunset` 写明 3:2 封面。
4. **画面描述**：主体、位置百分比、光线、前景与远景。
5. **Art direction**：手绘动画背景、水粉、纸纹；排除摄影与 3D。
6. **构图硬约束**：前三张要求左侧约 42% 低对比留白，供后期叠字。
7. **禁止项**：no text、no typography、no watermark、no logos、no people。

### 文案字段

[`网站文案.md`](网站文案.md) 按页面区块组织：首屏、精选作品表、岛屿手记、关于暮屿、画面设计说明、颜色表、后续编辑。作品表四列是：作品、封面标签、作品介绍、打开作品后。

可直接复制的首屏文案：

```text
MUYU ISLAND
让灵感靠岸。
这里是暮屿，一座用设计与代码搭起的小岛。
听一阵海浪，收藏一抹晚霞，画出自己的星座。
探索作品
```

可直接复制的配色：

```css
:root {
  --bg: #080F1E;     /* 海面与正文背景 */
  --text: #F8F6F1;   /* 标题与正文 */
  --peach: #FFB37E;  /* 按钮与强调色 */
  --muted: #A9B6C9;  /* 辅助文字 */
}
```

成品站 `style.css` 使用同一组色值，变量名为 `--bg`、`--text`、`--peach`、`--muted`。

### 预览页引用与源码复用

解压成品包后，页面用相对路径引用资源：

```html
<link rel="icon" href="assets/muyu.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
<script src="script.js" defer></script>
<img class="scene visible" src="assets/hero.webp" alt="">
```

替换插画时保持上述文件名。`hero.webp`、`stars.webp`、`tide.webp` 为横图，`sunset.webp` 为 3∶2。落日色卡的五个颜色写在 `script.js` 的 `colors` 数组：

```js
const colors = ["#451728", "#923443", "#DE544A", "#FF9556", "#FFE2A2"];
```

作品对话框通过按钮上的 `data-project` 对齐对话框 `id`：`ocean`、`palette`、`constellation`。复制整段交互时，同时带走对应的 `<dialog>` 与脚本函数。

[`网站文案.md`](网站文案.md) 末尾的后续编辑链接写成 `../personal-website/index.html` 这类路径。它们指向解压后的站点目录，或与本仓库并列的 `personal-website` 工作副本。在本仓库根目录直接点击这些相对链接会找不到文件，这是原文保留的编辑指引。

独立仓库 [personal-website](https://github.com/yuezehan49-dot/personal-website) 与 [halden-peaks](https://github.com/yuezehan49-dot/halden-peaks) 的后续提交不会自动写回本仓库 ZIP 或 PNG。

---

## 测试方式

在仓库根目录执行。先做归档完整性检查，再渲染 HTML 预览。

### 1. 文件、链接、ZIP、PNG

```sh
python3 scripts/check-archive.py
unzip -t original-site.zip
unzip -t muyu-site.zip
```

`check-archive.py` 会确认必备文件存在且非空、预览图是 PNG、两个 ZIP 成员与上文清单一致，并检查 Markdown 相对链接。`网站文案.md` 里指向 `../personal-website/` 的四处历史编辑路径会记为保留指针，不视为本次文档新增的死链。

### 2. 本地渲染成品站与原始站

```sh
rm -rf preview-muyu preview-original
unzip muyu-site.zip -d preview-muyu
unzip original-site.zip -d preview-original

python3 -m http.server 8080 --bind 127.0.0.1 --directory preview-muyu/personal-website &
python3 -m http.server 8081 --bind 127.0.0.1 --directory preview-original/personal-website &

curl -fsS -o /dev/null -w "%{http_code} /\n" http://127.0.0.1:8080/
curl -fsS -o /dev/null -w "%{http_code} /style.css\n" http://127.0.0.1:8080/style.css
curl -fsS -o /dev/null -w "%{http_code} /script.js\n" http://127.0.0.1:8080/script.js
curl -fsS -o /dev/null -w "%{http_code} /assets/hero.webp\n" http://127.0.0.1:8080/assets/hero.webp
curl -fsS -o /dev/null -w "%{http_code} /assets/tide.webp\n" http://127.0.0.1:8080/assets/tide.webp
curl -fsS -o /dev/null -w "%{http_code} /assets/sunset.webp\n" http://127.0.0.1:8080/assets/sunset.webp
curl -fsS -o /dev/null -w "%{http_code} /assets/stars.webp\n" http://127.0.0.1:8080/assets/stars.webp
curl -fsS http://127.0.0.1:8080/ | grep -F "让灵感靠岸"
curl -fsS http://127.0.0.1:8081/ | grep -F "你的名字"
```

期望静态资源返回 `200`，成品首页含「让灵感靠岸」，原始首页含「你的名字」。

### 3. 无头浏览器截图（可选）

```sh
google-chrome --headless=new --disable-gpu --hide-scrollbars --no-sandbox \
  --window-size=1440,960 --screenshot=/tmp/muyu-desktop.png \
  http://127.0.0.1:8080/

google-chrome --headless=new --disable-gpu --hide-scrollbars --no-sandbox \
  --window-size=390,844 --screenshot=/tmp/muyu-mobile.png \
  http://127.0.0.1:8080/
```

打开截图，确认桌面左侧标题、右侧灯塔，以及手机上方文字、右下灯塔都还在。

### 4. 人工对照清单

- 成品导航含「首页 / 作品 / 手记 / 关于」，声音按钮默认显示「听海」。
- 作品区三张卡片标题为「听潮」「落日色卡」「连星图」。
- 手记三条标题与 [`网站文案.md`](网站文案.md) 一致。
- 将窗口收到手机宽度，确认菜单可打开，标题没有压住灯塔。
- Halden Peaks 五张 PNG 都能打开，日景与夜景主体仍是同一栋塔楼。

校验结束后停止本地服务：

```sh
kill %1 %2 2>/dev/null || true
```

---

## 相关文档

- 产品需求与归档规范：[docs/PRD.md](docs/PRD.md)
- 暮屿文案：[网站文案.md](网站文案.md)
- 插画提示词：[image-prompts.md](image-prompts.md)
- 版本日志：[CHANGELOG.md](CHANGELOG.md)
- 暮屿成品仓库：[personal-website](https://github.com/yuezehan49-dot/personal-website)
- Halden Peaks 工程仓库：[halden-peaks](https://github.com/yuezehan49-dot/halden-peaks)
