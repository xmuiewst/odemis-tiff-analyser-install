from __future__ import annotations
import sys
import traceback
from pathlib import Path
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMessageBox
from ui import APP_STYLESHEET, apply_dark_plot_style
from ui.main_window import MainWindow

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

def main() -> int:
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
