# -*- mode: python ; coding: utf-8 -*-
import glob
import os
from PyInstaller.utils.hooks import collect_all

datas = []
binaries = []
hiddenimports = []

datas += [
    ('AttentiveModel_RP_6min', 'AttentiveModel_RP_6min'),
    ('AttentiveModel_HILIC_6min', 'AttentiveModel_HILIC_6min'),
]

tmp_ret = collect_all('dgl')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
# AttentiveFP imports dgllife lazily at runtime, so it must be collected explicitly
tmp_ret = collect_all('dgllife')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('torch')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('deepchem')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('rdkit')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]

try:
    import dgl
    dgl_dir = os.path.dirname(dgl.__file__)
    for pattern in ('graphbolt/libgraphbolt*.dylib', 'graphbolt/libgraphbolt*.so'):
        for lib in glob.glob(os.path.join(dgl_dir, pattern)):
            if not any(os.path.basename(b[0]) == os.path.basename(lib) for b in binaries):
                binaries.append((lib, 'dgl/graphbolt'))
except Exception as exc:
    print(f'WARNING: could not collect graphbolt library: {exc}')


a = Analysis(
    ['local_predict_gui.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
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
    [],
    exclude_binaries=True,
    name='RT_Predictor_v3.2',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='RT_Predictor_v3.2',
)

app = BUNDLE(
    coll,
    name='RT_Predictor_v3.2.app',
    info_plist={
        'CFBundleName': 'RT_Predictor',
        'CFBundleDisplayName': 'RT Predictor',
        'CFBundleShortVersionString': '3.2',
        'CFBundleVersion': '3.2',
        'NSHighResolutionCapable': True,
    },
)
