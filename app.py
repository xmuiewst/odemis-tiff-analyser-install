from __future__ import annotations
import sys
import traceback
from pathlib import Path
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMessageBox
from ui import APP_STYLESHEET, apply_dark_plot_style
from ui.main_window import MainWindow

CHECKS = []

def _register(name, fn):
    CHECKS.append((name, fn))

def _run_checks(sample: str | None = None) -> list[tuple[str, bool, str]]:
    results = []
    for name, fn in CHECKS:
        try:
            detail = fn(sample) if fn.__code__.co_argcount else fn()
            results.append((name, True, detail or ''))
        except Exception as error:
            results.append((name, False, f'{type(error).__name__}: {error}'))
    return results

def _fmt(results) -> str:
    lines = []
    for name, ok, detail in results:
        mark = 'OK  ' if ok else 'FAIL'
        lines.append(f'{mark}  {name}' + (f'   {detail}' if detail else ''))
    passed = sum(1 for _, ok, _ in results if ok)
    lines.append('')
    lines.append(f'passed {passed}/{len(results)}')
    return chr(10).join(lines)

def _check_numpy(sample=None):
    import numpy as np
    a = np.arange(9, dtype=np.uint16).reshape(3, 3)
    assert a.sum() == 36
    return 'numpy ' + np.__version__

def _check_scipy(sample=None):
    from scipy.signal import savgol_filter
    from scipy.optimize import curve_fit
    import numpy as np
    savgol_filter(np.arange(20, dtype=float), 5, 2)
    curve_fit(lambda x, a, b: a * x + b, np.arange(10.0), np.arange(10.0) * 2 + 1)
    return 'scipy ok'

def _check_tifffile(sample=None):
    import tifffile
    return 'tifffile ' + tifffile.__version__

def _check_imagecodecs(sample=None):
    import imagecodecs
    return 'imagecodecs ' + imagecodecs.__version__

def _check_lzw(sample=None):
    import numpy as np, tifffile, tempfile, os
    data = (np.arange(64, dtype=np.uint16).reshape(8, 8) * 7)
    path = os.path.join(tempfile.gettempdir(), '_odemis_lzw.tif')
    tifffile.imwrite(path, data, compression='lzw')
    back = tifffile.imread(path)
    os.remove(path)
    assert np.array_equal(data, back), 'round-trip mismatch'
    return 'LZW write and read ok'

def _check_matplotlib(sample=None):
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib.figure import Figure
    f = Figure()
    f.add_subplot(111).plot([1, 2, 3], [1, 4, 9])
    f.canvas.draw()
    return 'matplotlib ' + matplotlib.__version__

def _check_qtagg(sample=None):
    from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
    from matplotlib.figure import Figure
    canvas = FigureCanvasQTAgg(Figure(figsize=(2, 2)))
    canvas.figure.add_subplot(111).plot([1, 2], [3, 4])
    canvas.draw()
    return 'Qt Agg backend ok'

def _check_pillow(sample=None):
    from PIL import Image
    Image.new('RGB', (4, 4), (1, 2, 3))
    return 'Pillow ok'

def _check_read_sample(sample=None):
    if not sample:
        return 'skipped, no file given'
    import tifffile
    with tifffile.TiffFile(sample) as handle:
        return f'{len(handle.pages)} pages, {len(handle.series)} series'

def _register_all():
    _register('numpy', _check_numpy)
    _register('scipy', _check_scipy)
    _register('tifffile', _check_tifffile)
    _register('imagecodecs', _check_imagecodecs)
    _register('LZW write and read', _check_lzw)
    _register('matplotlib', _check_matplotlib)
    _register('Pillow', _check_pillow)
    _register('read sample file', _check_read_sample)

def _icon_path() -> str | None:
    base = Path(sys._MEIPASS) if hasattr(sys, '_MEIPASS') else Path(__file__).resolve().parent
    for name in ('assets/app.ico', 'assets/icon-256.png'):
        candidate = base / name
        if candidate.exists():
            return str(candidate)
    return None

def _install_exception_hook() -> None:
    def hook(exc_type, exc_value, exc_tb):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_tb)
            return
        detail = ''.join(traceback.format_exception(exc_type, exc_value, exc_tb))
        print(detail, file=sys.stderr)
        try:
            QMessageBox.critical(None, 'Unexpected error', detail[-1500:])
        except Exception:
            pass
    sys.excepthook = hook

def _run_selftest() -> int:
    sample = None
    args = sys.argv[1:]
    if '--selftest' in args:
        index = args.index('--selftest')
        if index + 1 < len(args):
            candidate = args[index + 1]
            if Path(candidate).exists():
                sample = candidate

    _register_all()
    results = _run_checks(sample)
    report = _fmt(results)

    out = Path.cwd() / 'selftest-report.txt'
    try:
        out.write_text(report, encoding='utf-8')
    except Exception:
        out = None

    print(report)

    app = QApplication.instance() or QApplication(sys.argv)
    text = report + (chr(10) + chr(10) + 'Saved to ' + str(out) if out else '')
    QMessageBox.information(None, 'Self test', text)

    return 0 if all(ok for _, ok, _ in results) else 1

def main() -> int:
    if '--selftest' in sys.argv:
        return _run_selftest()

    _install_exception_hook()
    app = QApplication(sys.argv)
    app.setOrganizationName('XMU')
    app.setApplicationName('ODEMIS TIFF Analyser')
    icon = _icon_path()
    if icon:
        app.setWindowIcon(QIcon(icon))
    app.setStyle('Fusion')
    app.setStyleSheet(APP_STYLESHEET)
    apply_dark_plot_style()
    window = MainWindow()
    if icon:
        window.setWindowIcon(QIcon(icon))
    window.show()
    return app.exec()

if __name__ == '__main__':
    raise SystemExit(main())
