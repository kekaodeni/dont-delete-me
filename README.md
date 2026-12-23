# Don't Delete Me!　别删我

**[Watch the film](https://kekaodeni.github.io/dont-delete-me/?lang=en)　·　[Download the master](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1600p60.mp4)　·　[简体中文](README.zh-CN.md)**

[![Don't Delete Me! A thesis, an impatient cursor and a folded corner](site/assets/cover.jpg)](https://kekaodeni.github.io/dont-delete-me/?lang=en)

Someone is cleaning up their desktop. One file has other plans.

*毕业论文_终版_真终版.txt* — roughly, *Thesis_Final_ReallyFinal.txt* — has 112.8 seconds to stay out of the bin. A wordless short by **kekaodeni**, made with Python, OpenGL and a chamber score.

[![An animated excerpt from the chase through ten software worlds](site/assets/chase.webp)](https://kekaodeni.github.io/dont-delete-me/?lang=en)

## Ten worlds, one cursor

| Start | World | What to watch for |
|---|---|---|
| 00:04.8 | Desktop | Error windows leave a staircase behind. |
| 00:16.8 | Terminal | The most dangerous button is on the title bar. |
| 00:24.8 | Paint | One dab of white paint makes a very convincing stunt double. |
| 00:34.8 | Spreadsheet | The sum has a grip. The reference has a breaking point. |
| 00:44.8 | Page layout | A picture moves one millimetre. The sea inside it stays perfectly still. |
| 00:58.8 | Download | At 99 percent, time takes on a different scale. |
| 01:10.8 | Layers | A hidden layer still has a thumbnail. |
| 01:18.8 | Editor | A missing semicolon gives a diagnostic some real bite. |
| 01:26.8 | Version control | Two branches head for the same exit. |
| 01:38.8 | Midnight | A new name changes everything. Stay for the last fold. |

## Take a copy

| [Release v1.0.0](https://github.com/kekaodeni/dont-delete-me/releases/tag/v1.0.0) | Format | Size |
|---|---|---:|
| [Master](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1600p60.mp4) | 2560 × 1600 · 60 fps · MP4 | 1.78 GB |
| [Screening copy](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-1000p60.mp4) | 1600 × 1000 · 60 fps · MP4 | 119 MB |
| [Poster](https://github.com/kekaodeni/dont-delete-me/releases/download/v1.0.0/Dont-Delete-Me-Cover.png) | 2560 × 1600 · PNG | 5.39 MB |

Both cuts include the same 48 kHz stereo track and 11 chapter markers, starting with a 4.8-second prologue. Verify the three files with [SHA256SUMS](SHA256SUMS). Pages serves the screening copy fetched from the release at deployment. Neither movie is stored in Git.

## Make the film

The paper has no face. Its performance lives in [folds and poses](src/cast.py), [deformed meshes and lighting](src/draw.py), and the [camera timeline](src/picture.py). Qt paints the desktop textures. The renderer sends 6,768 frames directly to FFmpeg. [Written cues](src/score.py) and [foley](src/spots.py) meet in [the mix](src/dub.py).

On Windows with 64-bit Python 3.12, OpenGL 3.3, FFmpeg with libx264, FFprobe and the [required fonts](BUILD.md), run these commands in PowerShell from a clean checkout.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py check
.\.venv\Scripts\python.exe build.py all
```

Open `dist/index.html` locally. The build retrieves 196 individually verified CC0 recordings. The film needs no input images or source videos. See [build notes](BUILD.md) for partial builds, playback from release files, and reproducibility limits.

**[MIT](LICENSE)** for original work. Recording credits, licenses and external dependencies are in [THIRD_PARTY.md](THIRD_PARTY.md).
