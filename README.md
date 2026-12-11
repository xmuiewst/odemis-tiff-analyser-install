<p align="center">
  <img src="assets/icon-256.png" width="110" alt="ODEMIS TIFF Analyser">
</p>

# ODEMIS TIFF Analyser

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776ab.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078d4.svg)]()
[![Version](https://img.shields.io/badge/Version-1.0-success.svg)]()

读取、浏览、分析并回写 **ODEMIS / Delmic SPARC** 阴极发光（CL）光谱 TIFF 的桌面工具。

本仓库是**安装版**：下载后双击 `install.bat` 即可完成安装，无需手动配置 Python 环境。

> 需要阅读源码、二次开发或嵌入其他流程？请看源码仓库 [odemis-tiff-analyser-python](https://github.com/xmuiewst/odemis-tiff-analyser-python)。
>
> 目标机器不能安装 Python？下载 Releases 里的 **便携版 zip**，解压后直接双击 `ODEMIS-Analyser.exe`。

![界面预览](docs/screenshot.png)

*主图显示峰值波长（可见光真彩映射），右上为双峰拟合结果，左下为高斯半高宽分布，右下为 ROI 平均光谱*

[中文](#中文) · [English](#english)

---

<a id="中文"></a>
## 中文

### 这是什么

ODEMIS 把一次 CL 采集写成多页 OME-TIFF：一张合成预览图、一张 SEM 巡视图、一张并发图，然后每个波长 bin 一页。**波长轴不在普通 TIFF 标签里**，而在第 0 页 `ImageDescription` 的 OME-XML 中，以每个 `Channel` 一个 `EmissionWavelength` 的形式存放。

本工具解析该结构并还原波长轴，在此基础上提供逐像素映射、光谱拟合、平滑降噪、趋势分析与格式回写。

### 特性

**读取**

- 解析 ODEMIS 多页 OME-TIFF，从 OME-XML 恢复逐通道波长（支持非均匀 bin 间距）
- 自动识别四类图像：合成预览图、SEM 巡视图、并发图、光谱栈
- 角分辨（Angle-resolved）数据自动识别，无波长标定时改用通道序号并明确标注，不臆造波长
- 无 `PageName` 标签的简化 TIFF 也能读取

**分析**

| 映射 | 含义 | 单位 |
| --- | --- | --- |
| Intensity | 滑块波段内的光谱积分 | counts |
| Peak WL | 峰值所在波长 | nm |
| Peak Int | 全谱最大计数 | counts |
| Centroid | 加权平均波长 | nm |
| Ratio | 双波段强度之比 | 无量纲 |
| Integ | 全波段积分 | counts |
| R² | 单峰拟合优度 | 0–1 |

- **三种半高宽**：半高宽法（0.3 s）、高斯拟合、洛伦兹拟合（各约 13 s），带逐像素进度提示与取消
- **多峰分解**：点击光谱图开启，峰数由 BIC 准则自动选择，剔除间距过近的冗余峰
- **平滑降噪**：Hann 平滑、Savitzky–Golay、PCA 降噪，处理前后可同图对照
- **趋势拟合**：Varshni、Arrhenius、线性、二次、幂律

**导出**

- **ODEMIS OME-TIFF**：完整四图像布局，可被 ODEMIS 直接打开
- **裁剪 TIFF**：仅含光谱页的轻量立方体
- PNG / CSV / MAT / PDF 图表

### 系统要求

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Windows 10 / 11（64 位）|
| Python | 3.11 或更高（安装脚本自动检测，缺失会提示下载地址）|
| 磁盘空间 | 约 700 MB |
| 网络 | 首次安装需联网下载依赖 |

### 安装

1. 点右上角 `Code` → `Download ZIP`，或 `git clone https://github.com/xmuiewst/odemis-tiff-analyser-install.git`
2. 解压到路径简洁的位置，例如 `D:\ODEMIS-Analyser`
3. 双击 `install.bat`，等待依赖下载完成（约 2–5 分钟）

安装脚本依次完成：检测 Python → 创建本地 `.venv` → 安装依赖 → 桌面创建快捷方式。**不改动系统 Python，不写注册表**，全部文件都在本目录内。

### 使用

双击桌面快捷方式 **ODEMIS TIFF Analyser**，或运行 `run.bat`。点 `Import TIFF` 载入 `.ome.tiff` 文件。

界面分四个面板：左上主图、右上点光谱、左下 ROI 图、右下 ROI 光谱。每张图下方有独立的七映射按钮、半高宽算法下拉、颜色轴下拉与导出菜单。

**几条上手要点**：

- 在主图点像素 → 右上显示该点光谱；在 ROI 图点像素 → 右下显示该点光谱，两者互不影响
- 框 ROI 需在主图上点两个对角点，第一点会显示青色圆圈
- 点击光谱图可开关多峰拟合，开启后自动跟随当前像素
- 线扫在任一图上点两个点即可，扫描路径会同时画在两张图上
- 每张映射图右侧带色标，标注当前映射的最小值与最大值



### 便携版（免 Python）

如果目标机器不能安装 Python，到 [Releases](https://github.com/xmuiewst/odemis-tiff-analyser-install/releases) 下载 `ODEMIS-Analyser-portable.zip`，解压后双击 `ODEMIS-Analyser.exe` 即可运行。

**目标机器不需要安装 Python**，也不需要 Visual C++ 运行库、Qt 或任何科学计算包——这些都已经打包在 `_internal` 目录里。

| 项目 | 说明 |
| --- | --- |
| 解压后体积 | 约 255 MB（约 2200 个文件）|
| 压缩包 | 约 103 MB |
| 首次启动 | 2–4 秒 |
| 需要安装 | 无 |

**系统要求**（这是硬性下限）：

- Windows 10 1809 或更高 / Windows 11，64 位
- CPU 支持 SSE4.2（2010 年后的处理器基本都满足）
- 不需要管理员权限，解压到任意可写目录即可

> Qt 6 需要 Windows 10 1809+，Windows 7/8 无法运行，这一点无法绕过。

#### 打不开时先自检

便携版内置了依赖自检。在解压目录打开命令行执行：

```bash
ODEMIS-Analyser.exe --selftest
```

会弹出检查结果，同时写入 `selftest-report.txt`。逐项确认 numpy、scipy、tifffile、imagecodecs、LZW 读写、matplotlib、Pillow 是否正常：

```
OK    numpy   numpy 2.4.6
OK    scipy   scipy ok
OK    tifffile   tifffile 2026.3.3
OK    imagecodecs   imagecodecs 2026.3.6
OK    LZW write and read   LZW write and read ok
OK    matplotlib   matplotlib 3.11.2
OK    Pillow   Pillow ok

passed 8/8
```

也可以指定一个文件一并测试读取：

```bash
ODEMIS-Analyser.exe --selftest D:\data\scan.ome.tiff
```

如果全部 OK 但界面仍打不开，通常是显卡驱动问题，可尝试设置环境变量 `QT_OPENGL=software` 后重新启动。
### 参数速查

| 参数 | 位置 | 范围 | 默认 |
| --- | --- | --- | --- |
| Min / Max WL | 右侧滑块 | 文件实际波长范围 | 全波段 |
| 映射模式 | 图下方按钮 | 7 种 | Intensity |
| 半高宽算法 | 图下方下拉 | Half-max / Gaussian / Lorentzian | Half-max |
| 颜色轴 | 图下方下拉 | 8 种 | Parula |
| 显示模式 | 右侧下拉 | CL band / SEM 各图层 | CL band |
| 平滑窗口 | 右侧 | Off / 3 / 5 / 9 / 15 / 25 pt | Off |
| 降噪 | 右侧 | Off / SG 5 / SG 9 / PCA 2–6 | Off |
| 趋势模型 | 趋势面板 | 5 种 | Varshni |

**三个常被误判的取值**：

1. 平滑窗口越大，窄峰被压得越狠。25 pt 跨度约 10 nm，足以把半高宽 18 nm 的峰削掉一半。看趋势用 15–25 pt，量峰位峰宽用 3–9 pt。
2. PCA 分量越少越平滑，但可能吃掉真实弱峰。4 分量保留 99.8% 方差，是安全起点。
3. 波段滑块只影响 `Intensity` 与 `Ratio`，其余五个映射永远用全波段。

### 导出与 ODEMIS 兼容性

导出的 OME-TIFF 与源文件结构同构：四个 TIFF 序列、`SubFileType` 标记、LZW 压缩、逐通道 `EmissionWavelength`、`TiffData` 的 `FirstC` 映射、`Plane` 记录、`Channel` 内的 `Filter` 与 `DetectorSettings`，以及原样保留的 `ExtraSettings` 采集参数。

经与仪器原始文件逐项核对：页数、序列划分、页名与像素数据完全一致，可直接在 ODEMIS 中打开。

### 故障排除

**提示「没有找到 Python 3.11 或更高版本」**
到 https://www.python.org/downloads/ 下载安装，安装时**务必勾选 “Add python.exe to PATH”**。

**依赖下载失败**
网络问题。删除 `.venv` 后重新运行 `install.bat`，或手动换镜像：

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**双击 run.bat 一闪而过**
尚未安装。先运行 `install.bat`。

**启动后界面空白或字体异常**
系统缺少中文字体。安装微软雅黑或任意中文字体后重启程序。

**导入文件报 `could not import name 'lzw_decode'`**
依赖装到了有问题的 imagecodecs 版本。在安装目录执行：

```bash
.venv\Scripts\python.exe -m pip install "imagecodecs<=2026.3.6"
```

或删除 `.venv` 后重新运行 `install.bat`。

**导入文件报 `requires the 'imagecodecs' package`**
依赖未装全。删除 `.venv` 重新安装。

### 从源码运行

跳过安装脚本，手动执行：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

或用 conda：

```bash
conda env create -f environment.yml
conda activate odemis-py
python app.py
```

### 目录结构

```
install.bat          一键安装
run.bat              启动程序
uninstall.bat        卸载
requirements.txt     依赖清单
environment.yml      conda 环境定义
app.py               程序入口
core/                数据读取、映射、拟合、处理、导出
  reader.py            OME-TIFF 解析
  mappings.py          七种逐像素映射
  fitting.py           单峰与多峰拟合
  processing.py        平滑与降噪
  colormaps.py         可见光色图与标准色图
  geometry.py          ROI 与线扫几何
  trends.py            Varshni / Arrhenius 等趋势拟合
  writer.py            OME-TIFF 写出
ui/                  界面组件
  main_window.py       主窗口与交互编排
  map_panel.py         映射图面板
  spectrum_panel.py    光谱面板
  result_dialogs.py    ROI 平均与线扫结果窗口
  trend_dialog.py      趋势拟合面板
  widgets.py           图像视图与绘图画布
  theme.py             深色主题
docs/                文档资源
```

### 卸载

运行 `uninstall.bat`，删除虚拟环境与桌面快捷方式。源码保留，可随时重新安装。

### 许可

MIT，见 [LICENSE](LICENSE)。

---
<a id="english"></a>
## English

A desktop tool for reading, exploring, analysing and writing back **ODEMIS / Delmic SPARC** cathodoluminescence spectral TIFF files.

This repository is the **installable distribution**: download it and double-click `install.bat`. No manual Python setup required.

> Reading the source, extending it or embedding it in a pipeline? Use the source repository [odemis-tiff-analyser-python](https://github.com/xmuiewst/odemis-tiff-analyser-python).
>
> Cannot install Python on the target machine? Download the **portable zip** from Releases and double-click `ODEMIS-Analyser.exe`.

### What it does

ODEMIS writes one CL acquisition as a multi-page OME-TIFF: a composited preview, a SEM survey image, a concurrent image, then one page per wavelength bin. **The wavelength axis is not in the ordinary TIFF tags** — it lives in the OME-XML of page 0, as one `EmissionWavelength` per `Channel`.

This tool parses that structure, recovers the axis, and builds per-pixel maps, fitted spectra, trend analyses and ODEMIS-compatible exports on top of it.

### Features

**Reading**

- Parses multi-page ODEMIS OME-TIFF and recovers one wavelength per channel, including non-uniform bin spacing
- Recognises all four image kinds: preview, SEM survey, concurrent, spectral stack
- Detects angle-resolved data and switches to a channel index instead of inventing a wavelength axis
- Reads simplified TIFFs that carry no `PageName` tag

**Analysis**

| Mapping | Meaning | Unit |
| --- | --- | --- |
| Intensity | Integral inside the slider band | counts |
| Peak WL | Wavelength of the maximum | nm |
| Peak Int | Maximum count over the full spectrum | counts |
| Centroid | Weighted mean wavelength | nm |
| Ratio | Ratio of two band integrals | dimensionless |
| Integ | Integral over the whole spectrum | counts |
| R² | Single-peak goodness of fit | 0-1 |

- **Three FWHM methods**: half-maximum (0.3 s), Gaussian and Lorentzian fits (about 13 s each), with per-row progress and a working cancel
- **Multi-peak decomposition**: click a spectrum to toggle; the peak count is chosen by BIC and near-coincident peaks are rejected
- **Smoothing and denoising**: Hann smoothing, Savitzky-Golay and PCA, with the raw trace drawn alongside for comparison
- **Trend fits**: Varshni, Arrhenius, linear, quadratic and power law

**Export**

- **ODEMIS OME-TIFF**: full four-image layout that ODEMIS opens directly
- **Cropped TIFF**: lightweight spectral-only cube
- PNG / CSV / MAT / PDF figures

### Requirements

| Item | Requirement |
| --- | --- |
| OS | Windows 10 / 11, 64-bit |
| Python | 3.11 or newer (detected by the installer; a download link is shown if missing) |
| Disk | about 700 MB |
| Network | required for the first install |

### Install

1. Click `Code` → `Download ZIP`, or `git clone https://github.com/xmuiewst/odemis-tiff-analyser-install.git`
2. Extract somewhere with a plain path, for example `D:\ODEMIS-Analyser`
3. Double-click `install.bat` and wait for the dependencies (2-5 minutes)

The script detects Python, creates a local `.venv`, installs the dependencies and adds a desktop shortcut. It **never touches the system Python and writes no registry entries**; everything stays inside this folder.

### Usage

Double-click the **ODEMIS TIFF Analyser** shortcut, or run `run.bat`. Click `Import TIFF` to load a `.ome.tiff` file.

The window is four panels: main map, point spectrum, ROI map, ROI spectrum. Each map carries its own seven mapping buttons, FWHM dropdown, colour-axis dropdown and export menu.

**Getting started**

- Click the main map to read that pixel in the upper spectrum; click the ROI map to read it in the lower one. The two selections are independent.
- Define an ROI with two opposite corners on the main map; the first corner shows a cyan ring.
- Click a spectrum to toggle multi-peak fitting, which then follows the pixel.
- Line scan accepts two points on either map and draws the path on both.
- Every scalar map carries a colour bar with its own minimum and maximum.



### Portable build (no Python)

If the target machine cannot install Python, grab `ODEMIS-Analyser-portable.zip` from [Releases](https://github.com/xmuiewst/odemis-tiff-analyser-install/releases) and double-click `ODEMIS-Analyser.exe`.

**The target machine needs no Python**, no Visual C++ runtime, no Qt and no scientific stack — everything ships inside `_internal`.

| Item | Value |
| --- | --- |
| Unpacked | about 255 MB, roughly 2200 files |
| Archive | about 103 MB |
| Cold start | 2-4 seconds |
| Installation | none |

**System requirements** (hard floor):

- Windows 10 1809 or newer / Windows 11, 64-bit
- CPU with SSE4.2 (every processor from roughly 2010 onward)
- No administrator rights; extract to any writable folder

> Qt 6 requires Windows 10 1809 or newer. Windows 7 and 8 cannot run it, and that cannot be worked around.

#### Self-test when it will not open

The portable build carries a dependency check. From a command prompt in the extracted folder:

```bash
ODEMIS-Analyser.exe --selftest
```

It shows the result in a dialog and writes `selftest-report.txt`. Each line confirms one component: numpy, scipy, tifffile, imagecodecs, an LZW write/read round-trip, matplotlib and Pillow.

Add a path to also test reading a real file:

```bash
ODEMIS-Analyser.exe --selftest D:\data\scan.ome.tiff
```

If everything passes but the window stays hidden, it is usually a graphics driver issue; try setting `QT_OPENGL=software` before launching.
### Parameter reference

| Parameter | Location | Range | Default |
| --- | --- | --- | --- |
| Min / Max WL | Right-hand sliders | Wavelengths present in the file | Full range |
| Mapping | Buttons under each map | Seven modes | Intensity |
| FWHM method | Dropdown under each map | Half-max / Gaussian / Lorentzian | Half-max |
| Colour axis | Dropdown under each map | Eight palettes | Parula |
| Display mode | Right column | CL band / SEM layers | CL band |
| Smoothing | Right column | Off / 3 / 5 / 9 / 15 / 25 pt | Off |
| Denoise | Right column | Off / SG 5 / SG 9 / PCA 2-6 | Off |
| Trend model | Trend panel | Five models | Varshni |

**Three settings that are easy to misjudge**

1. A wider smoothing window flattens narrow peaks. At 25 pt the window spans about 10 nm, enough to halve an 18 nm feature. Use 15-25 pt for an envelope, 3-9 pt when position or width matters.
2. Fewer PCA components is smoother but can swallow real weak peaks. Four components retain 99.8 % of the variance and is a safe starting point.
3. The band sliders only affect `Intensity` and `Ratio`; the other five mappings always use the full spectrum.

### Export and ODEMIS compatibility

The exported OME-TIFF mirrors the source layout: four TIFF series, the `SubFileType` marker, LZW compression, one `EmissionWavelength` per channel, `FirstC` mapping in `TiffData`, `Plane` entries, `Filter` and `DetectorSettings` inside each channel, and the original `ExtraSettings` acquisition parameters.

Checked field by field against an instrument file: page count, series layout, page names and pixel data are identical, and the result opens directly in ODEMIS.

### Troubleshooting

**"No Python 3.11 or newer found"** — install from https://www.python.org/downloads/ and tick *Add python.exe to PATH* during setup.

**Dependency download fails** — network issue. Delete `.venv` and run `install.bat` again, or use a mirror:

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**run.bat closes immediately** — not installed yet; run `install.bat` first.

**Blank window or broken fonts** — the system lacks CJK fonts. Install one and restart.

**`requires the 'imagecodecs' package`** — incomplete install. Delete `.venv` and reinstall.

### Run from source

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Or with conda:

```bash
conda env create -f environment.yml
conda activate odemis-py
python app.py
```

### Project layout

```
install.bat          one-click installer
run.bat              launch the app
uninstall.bat        remove the environment
requirements.txt     dependency list
environment.yml      conda environment
app.py               entry point
core/                reading, mapping, fitting, processing, export
  reader.py            OME-TIFF parsing
  mappings.py          the seven per-pixel mappings
  fitting.py           single and multi-peak fitting
  processing.py        smoothing and denoising
  colormaps.py         visible-light ramp and standard palettes
  geometry.py          ROI and line-scan geometry
  trends.py            Varshni, Arrhenius and friends
  writer.py            OME-TIFF output
ui/                  interface
  main_window.py       window and interaction wiring
  map_panel.py         mapping panel
  spectrum_panel.py    spectrum panel
  result_dialogs.py    ROI average and line-scan windows
  trend_dialog.py      trend panel
  widgets.py           image view and plot canvas
  theme.py             dark theme
docs/                documentation assets
```

### Uninstall

Run `uninstall.bat` to remove the virtual environment and the desktop shortcut. The source stays in place, so you can reinstall at any time.

### License

MIT, see [LICENSE](LICENSE).