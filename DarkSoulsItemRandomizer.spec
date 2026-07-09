# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['randomizer_gui.py'],
    pathex=[],
    binaries=[],
    datas=[('favicon.gif', '.'), ('favicon.ico', '.'), ('version.txt', '.'), ('tcl_runtime\\tcl_library', '_tcl_data'), ('tcl_runtime\\tk_library', '_tk_data')],
    hiddenimports=['_tkinter'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='DarkSoulsItemRandomizer',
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
    icon=['favicon.ico'],
)
