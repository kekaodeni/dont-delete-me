# Projection notes · 构建说明

## Rebuild the film

Use a clean directory. The reference environment was Windows 11 x64, CPython 3.12.8, a desktop OpenGL 3.3 core context, FFmpeg 9.0 with libx264 and AAC, and FFprobe on PATH. Use a local interactive desktop with a graphics driver. Install [Source Han Serif SC](https://github.com/adobe-fonts/source-han-serif/releases) including Heavy, Microsoft YaHei, Tahoma and Consolas. Qt uses other system fallbacks for symbols. Allow 16 GB of free disk space for intermediates and the two outputs. Commands below are for PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py check
.\.venv\Scripts\python.exe build.py all
```

Open **dist/index.html** locally. Run builds in a separate directory from any copies you wish to keep. The encoder writes to `work/` and replaces files in `dist/`. It never reads a previous edition of the film.

| build.py job | What it does |
|---|---|
| check | Create the graphics context, draw ten native reference frames and print exact RGBA hash comparisons. A false comparison can result from subpixel rounding. |
| fetch | Download the 177 VSCO recordings and 19 foley clips, verify SHA-256, and populate voices/. |
| audio | Verify inputs, render a 108 s mix and 4.8 s overture, and check levels. |
| frames | Render the prologue and ten reels with Qt, OpenGL and FFmpeg. No frame dump is needed. |
| package | After frames and audio, encode two sizes and join the 288-frame prologue, preserving audio preroll. |
| player | Build the offline player and its reference page from dist/. |
| all | Run audio, frames, package and player in order. |

The release is a fixed screening copy. Graphics drivers, installed fonts, floating-point math, encoder versions and threading can affect pixels and compressed bytes. Use the [checksums](SHA256SUMS) for the original downloads. They are not pass criteria for a new render. The build verifies input recordings and aborts on a missing or changed source. To use a local cache, populate the exact paths under voices/ listed in [recordings.json](src/recordings.json).

## Use the release files directly

With the dependencies above, place the [three downloads](https://github.com/kekaodeni/dont-delete-me/releases/tag/v1.0.0) under `dist/` in a clean checkout. The following commands keep the English filenames and make working copies. No graphics context or audio sample downloads are needed for this step.

```powershell
Copy-Item dist/Dont-Delete-Me-1600p60.mp4 dist/别删我_2560x1600_60.mp4
Copy-Item dist/Dont-Delete-Me-1000p60.mp4 dist/别删我_1600x1000_60.mp4
Copy-Item dist/Dont-Delete-Me-Cover.png dist/封面.png
.\.venv\Scripts\python.exe build.py player
```

For the bilingual website, copy the 1000p release to `site/film.mp4` and run `py -m http.server --directory site 8000`. Open http://localhost:8000/. The Pages workflow downloads this same file during deployment and checks its SHA-256. The website is independent of the renderer.

## 复现说明

建议在 Windows 11 x64 本地桌面使用 Python 3.12、OpenGL 3.3 驱动及带 libx264 和 AAC 的 FFmpeg 9.0。确保 FFmpeg 和 FFprobe 在 PATH 中，并安装思源宋体简体中文版（含 Heavy）、微软雅黑、Tahoma 和 Consolas。其他符号由系统字体回退。预留约 16 GB 构建空间。在独立目录中按本页第一段 PowerShell 命令安装并执行，完成后打开 `dist/index.html`。

- `check` 试绘十幕首帧。显卡取整、字体、浮点运算和编码器版本会影响像素与成片字节，逐帧完全相同的比较可能显示 False。SHA256SUMS 用于验证发行附件。
- `audio` 会核对并按需下载 196 份 CC0 录音，分别合成正片和片头。原始录音位于 voices/，可预置对应校验值的文件。来源失效或校验失败会停止构建。
- `frames` 直接把片头及十幕画面送入编码器。`package` 使用上述两步的结果封装双版本，保留首段音频预卷。`player` 生成离线播放器和放映手册。`all` 按顺序完成这四步。构建使用 work/ 和 dist/ 并会覆盖同名输出，请与收藏版分开存放。
- 如果只想配套离线播放器，下载 Release 的三个附件放入 dist/，按上方第二段命令复制为中文文件名并运行 player，无需渲染或下载录音。
- 网站独立部署。将轻量版复制到 site/film.mp4，运行上方的本地 HTTP 服务即可预览。GitHub Pages 在部署时从 Release 下载并校验轻量版。
