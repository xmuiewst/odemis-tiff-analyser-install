# ODEMIS TIFF Analyser

读取、浏览、分析并回写 **ODEMIS / Delmic SPARC** 阴极发光（CL）光谱 TIFF 的桌面工具。

本仓库是**安装版**：下载后双击 `install.bat` 即可完成安装，无需手动配置 Python 环境。

[中文](#中文) · [English](#english)

---

<a id="中文"></a>
## 中文

### 系统要求

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Windows 10 / 11（64 位）|
| Python | 3.11 或更高（安装时自动检测，没有会提示下载地址）|
| 磁盘空间 | 约 700 MB（虚拟环境 + 依赖）|
| 网络 | 首次安装需要联网下载依赖 |

### 安装

1. 下载本仓库（点右上角 `Code` → `Download ZIP`），或 `git clone`
2. 解压到一个**路径不含特殊字符**的位置，例如 `D:\ODEMIS-Analyser`
3. 双击 `install.bat`
4. 等待依赖下载完成（约 2–5 分钟）

安装脚本会完成四件事：检测 Python、创建独立虚拟环境 `.venv`、安装依赖、在桌面创建快捷方式。

整个过程不修改系统 Python，也不写注册表，全部文件都在本目录内。

### 使用

双击桌面快捷方式 **ODEMIS TIFF Analyser**，或在本目录运行 `run.bat`。

启动后点 `Import TIFF` 载入 ODEMIS 采集的 `.ome.tiff` 文件。完整的操作说明见主文档，要点如下：

- **七种映射**：积分强度、峰值波长、峰值强度、质心波长、双波段比、全谱积分、拟合优度 R²
- **三种半高宽**：半高宽法、高斯拟合、洛伦兹拟合，自动剔除物理上不成立的拟合
- **光谱拟合**：点击光谱图开启，多峰自动分解，峰数由 BIC 准则选择
- **平滑降噪**：Hann 平滑、Savitzky–Golay、PCA 降噪
- **趋势拟合**：Varshni、Arrhenius、线性、二次、幂律
- **双路导出**：完整四图像 ODEMIS OME-TIFF（可被 ODEMIS 直接打开）、轻量裁剪立方体

### 卸载

运行 `uninstall.bat`，删除虚拟环境与桌面快捷方式。源码保留，可随时重新安装。

### 手动安装（备用）

如果安装脚本无法运行，可手动执行：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

网络较慢时可换国内镜像：

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 常见问题

**提示「没有找到 Python 3.11 或更高版本」**
到 https://www.python.org/downloads/ 下载安装，安装时**务必勾选 “Add python.exe to PATH”**。

**依赖下载卡住或失败**
网络问题。删除 `.venv` 目录后重新运行 `install.bat`，或按上文改用国内镜像手动安装。

**双击 run.bat 一闪而过**
说明尚未安装。先运行 `install.bat`。

**安装路径含中文或空格**
通常没问题，但个别系统上可能出现异常。建议安装在 `D:\ODEMIS-Analyser` 这类纯英文路径。

### 目录结构

```
install.bat          一键安装
run.bat              启动程序
uninstall.bat        卸载
requirements.txt     依赖清单
environment.yml      conda 环境定义（替代方案）
app.py               程序入口
core/                数据读取、映射、拟合、导出
ui/                  界面组件与主题
.venv/               安装后生成的虚拟环境（不纳入版本控制）
```

### 许可

MIT，见 [LICENSE](LICENSE)。

---

<a id="english"></a>
## English

A desktop tool for reading, exploring, analysing and writing back ODEMIS / Delmic SPARC cathodoluminescence spectral TIFF files.

This repository is the **installable distribution**: download it and double-click `install.bat`; no manual Python setup required.

### Requirements

| Item | Requirement |
| --- | --- |
| OS | Windows 10 / 11, 64-bit |
| Python | 3.11 or newer (detected automatically; a download link is shown if missing) |
| Disk | about 700 MB for the virtual environment and dependencies |
| Network | required for the first install |

### Install

1. Download the repository (`Code` → `Download ZIP`) or `git clone`
2. Extract somewhere with a plain path, for example `D:\ODEMIS-Analyser`
3. Double-click `install.bat`
4. Wait for the dependencies to download, roughly 2-5 minutes

The script detects Python, creates a local `.venv`, installs the dependencies and adds a desktop shortcut. It never touches the system Python and writes nothing outside this folder.

### Use

Double-click the **ODEMIS TIFF Analyser** shortcut, or run `run.bat`. Click `Import TIFF` to load an ODEMIS `.ome.tiff` acquisition.

Highlights: seven per-pixel mappings; three FWHM methods with physical rejection; click-to-fit multi-peak decomposition with BIC peak selection; Hann, Savitzky-Golay and PCA processing; Varshni, Arrhenius, linear, quadratic and power-law trend fits; and two exports, including a full four-image OME-TIFF that ODEMIS opens directly.

### Uninstall

Run `uninstall.bat` to remove the virtual environment and the shortcut. The source stays in place, so you can reinstall at any time.

### Manual install

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Troubleshooting

**"No Python 3.11 or newer found"** — install it from https://www.python.org/downloads/ and tick *Add python.exe to PATH* during setup.

**Dependency download stalls** — network issue. Delete `.venv` and run `install.bat` again.

**run.bat closes immediately** — the package is not installed yet; run `install.bat` first.

### License

MIT, see [LICENSE](LICENSE).
