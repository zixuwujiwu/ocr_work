# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['run.py'],
    pathex=[],
    binaries=[],
    datas=[('config', 'config'), ('icon.ico', '.'), ('启动截图OCR工具.vbs', '.')],
    hiddenimports=['PIL._tkinter_finder', 'pytesseract', 'pyautogui', 'pywin32', 'keyboard', 'psutil', 'pystray', 'win32com.client', 'win32gui', 'win32con', 'win32api', 'win32process', 'win32clipboard'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'numpy', 'scipy', 'pandas', 'jupyter', 'IPython', 'notebook', 'tornado', 'zmq', 'PyQt5', 'PyQt6', 'PySide2', 'PySide6', 'wx'],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ScreenshotOCR',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
