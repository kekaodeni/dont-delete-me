# 别删我：毕业论文_终版_真终版.txt 的越狱

**[在线观看](https://kekaodeni.github.io/dont-delete-me/?lang=zh)　·　[下载高清母版](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1600p60.mp4)　·　[English](README.md)**

[![别删我，折起纸角的毕业论文和追来的金属光标](site/assets/cover.jpg)](https://kekaodeni.github.io/dont-delete-me/?lang=zh)

有人要清理桌面。一篇改了无数遍的论文，决定自己再改一次。

从回收站到午夜桌面，留给 `毕业论文_终版_真终版.txt` 的时间只有 112.8 秒。由 **kekaodeni** 创作，使用 Python 和 OpenGL 绘制的无对白短片，配以原创室内乐。

[![论文逃离回收站，穿过表格、排版页面与编辑器的动画节选](site/assets/chase.webp)](https://kekaodeni.github.io/dont-delete-me/?lang=zh)

## 十个世界，一只光标

| 起点 | 场景 | 留意这个瞬间 |
|---|---|---|
| 00:04.8 | 复古桌面 | 报错窗口的残影搭成了逃生梯。 |
| 00:16.8 | 命令行 | 最危险的按钮藏在标题栏上。 |
| 00:24.8 | 画板 | 只蘸一点白漆，就能印出一个替身。 |
| 00:34.8 | 电子表格 | 求和有吸力，引用却有拉断的时候。 |
| 00:44.8 | 文档排版 | 挪动配图一毫米。唯一平静的地方，是图里的海。 |
| 00:58.8 | 下载 | 走到 99%，时间忽然换了个单位。 |
| 01:10.8 | 图层 | 关了小眼睛，缩略图还在。 |
| 01:18.8 | 编辑器 | 拿走一个分号，报错波浪线立刻有了用武之地。 |
| 01:26.8 | 版本控制 | 两条分支，只有一个出口。 |
| 01:38.8 | 午夜桌面 | 换个名字，命运就此改变。别错过最后一下折角。 |

## 收藏影片

| [正式发行 v1.0.0](https://github.com/kekaodeni/dont-delete-me/releases/tag/v1.0.0) | 格式 | 大小 |
|---|---|---:|
| [高清母版](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1600p60.mp4) | 2560 × 1600 · 60 fps · MP4 | 1.78 GB |
| [轻量预览](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1000p60.mp4) | 1600 × 1000 · 60 fps · MP4 | 119 MB |
| [无损封面](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-Cover.png) | 2560 × 1600 · PNG | 5.39 MB |

两份影片均包含 4.8 秒片头、相同的 48 kHz 立体声音轨和 11 个章节。三个附件可用 [SHA256SUMS](SHA256SUMS) 核对。Pages 部署时从发行版取回轻量片，两份视频均存放于 Release，Git 历史不含 MP4。

## 从源码放映

论文没有五官。它靠[折角与姿态](src/cast.py)、[曲面变化与光影](src/draw.py)和[镜头调度](src/picture.py)表演。Qt 绘制桌面与软件纹理，渲染器把 6,768 帧直接送入 FFmpeg。[乐谱](src/score.py)和[拟音](src/spots.py)在[混音台](src/dub.py)汇合。

在 Windows 安装 64 位 Python 3.12、OpenGL 3.3 驱动、带 libx264 的 FFmpeg、FFprobe 及[所需字体](BUILD.md)，在仓库根目录打开 PowerShell。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py check
.\.venv\Scripts\python.exe build.py all
```

完成后双击 `dist/index.html`。构建会下载并逐一校验 196 份 CC0 录音。画面由程序生成，不需要输入图片或视频。分步构建、直接使用发行附件生成离线播放器和复现差异见[构建说明](BUILD.md)。

原创部分采用 [MIT 许可](LICENSE)。音源逐项出处、授权及外部依赖见[第三方致谢](THIRD_PARTY.md)。
