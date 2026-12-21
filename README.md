<div align="center">
<img src="docs/logo.svg" alt="设计笔记 · Design Notes Logo" width="80">
<h1>设计笔记 · Design Notes</h1>
<p>从一句文案到一张图，再到可以运行的网页。这里保存每一步能交接的文件。</p>
<p><code>Markdown</code> · <code>WebP</code> · <code>HTML</code> · <code>CSS</code> · <code>JavaScript</code> · <code>ZIP</code></p>
</div>

[查看版本与修改日志](CHANGELOG.md)

![暮屿桌面稿](previews/desktop.png)

| 暮屿 · 移动端 | Halden Peaks · 移动端 |
| --- | --- |
| ![暮屿](previews/mobile.png) | ![雪山公寓](halden-peaks/hero-mobile.png) |

## 核心流程与生成结果示例

读[网站文案](网站文案.md)，再对照[四组插画提示词](image-prompts.md)和[长页成品](previews/full-page.png)。例如「让灵感靠岸」需要放在首屏左侧，hero.webp 的构图就把灯塔放到右侧岩壁，左侧海面留出低对比区域。验收时先看文字是否清楚，再看手机版是否还留得下灯塔。

另一个案例是 Halden Peaks。对照[建筑外景](halden-peaks/hero-desktop.png)、[室内](halden-peaks/residence.png)、[夜景](halden-peaks/night.png)和[夜景移动端](halden-peaks/night-mobile.png)，检查同一个项目在不同光线和屏幕比例下如何保持主体位置。

## 安装与本地复现

只看设计稿可以直接打开仓库中的图片。要体验暮屿，请用 Git、unzip 与 Python 3 执行以下命令。

```sh
git clone https://github.com/yuezehan49-dot/design-notes.git
cd design-notes
unzip muyu-site.zip -d preview-build
python3 -m http.server 8080 --bind 127.0.0.1 --directory preview-build/personal-website
```

访问 [本地预览](http://127.0.0.1:8080/)。原始版和成品版都有 personal-website 子目录，比较时请解压到不同位置。

## 技术栈、项目结构与接口

| 文件 | 格式和交付用途 |
| --- | --- |
| [original-site.zip](original-site.zip) | 早期 HTML、CSS 和 JavaScript，适合比对结构 |
| [muyu-site.zip](muyu-site.zip) | 包含插画、字体和脚本的完整静态站点 |
| [previews](previews/) | 暮屿桌面、手机和整页 PNG |
| [halden-peaks](halden-peaks/) | 建筑站五张画面，完整工程见 [Halden Peaks](https://github.com/yuezehan49-dot/halden-peaks) |

档案通过 Markdown、图片路径和 ZIP 文件交接。插画提示词以文件名为索引，替换插画需要同步检查站点 assets 引用。此仓库没有后端 API，也不提供在线生图服务。[暮屿源码](https://github.com/yuezehan49-dot/personal-website) 的后续变化不会自动回写历史 ZIP。

## 功能排期与测试

- **已完成**　原始稿与成品归档、文字和插画提示词、两组多端截图。
- **下一轮建议**　为每次站点更新保留同尺寸截图与变更原因。
- **尚未提供**　自动截图对比、图像生成任务和在线编辑器。

执行 `unzip -t muyu-site.zip` 与 `unzip -t original-site.zip` 检查压缩包完整性。打开成品，逐项核对灯塔首屏、听潮、落日色卡、连星图与手记。再缩到手机宽度查看文字遮挡、溢出与按钮可达性。
