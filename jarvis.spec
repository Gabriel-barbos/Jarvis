# -*- coding: utf-8 -*-
import os
import glob

block_cipher = None

# === DADOS PARA INCLUIR NO EXECUTÁVEL ===
datas = []

# === PLANILHAS EXCEL (automático) ===
excel_files = glob.glob("*.xlsx") + glob.glob("*.xls")
for excel_file in excel_files:
    datas.append((excel_file, '.'))
    print(f"Incluindo planilha: {excel_file}")

# === SETUPAUTOMATION COMPLETA ===
if os.path.exists('SetupAutomation'):
    datas.append(('SetupAutomation', 'SetupAutomation'))

# === SCRIPTS PYTHON PRINCIPAIS ===
python_scripts = ['qtgo_automation.py', 'add_vehicle.py', 'remove_vehicle.py', 'remove_billing.py']
for script in python_scripts:
    if os.path.exists(script):
        datas.append((script, '.'))

# === ❌ CHROMIUM REMOVIDO DO EXECUTÁVEL! ===
# Chromium ficará APENAS na pasta externa para evitar duplicação

# === ❌ PLAYWRIGHT BROWSERS REMOVIDO! ===
# Remove duplicação de browsers

a = Analysis(
    ['menu.py'],
    pathex=[],
    binaries=[],
    datas=datas,  # SEM chromium aqui!
    hiddenimports=[
        # === SELENIUM - MANTÉM CORREÇÕES ===
        'selenium',
        'selenium.webdriver',
        'selenium.webdriver.chrome',
        'selenium.webdriver.chrome.service',
        'selenium.webdriver.chrome.options',
        'selenium.webdriver.chrome.webdriver',
        'selenium.webdriver.common',
        'selenium.webdriver.common.by',
        'selenium.webdriver.common.keys',
        'selenium.webdriver.common.service',
        'selenium.webdriver.common.options',
        'selenium.webdriver.support',
        'selenium.webdriver.support.ui',
        'selenium.webdriver.support.wait',
        'selenium.webdriver.support.expected_conditions',
        'selenium.common',
        'selenium.common.exceptions',
        'selenium.webdriver.remote',
        'selenium.webdriver.remote.webdriver',
        'selenium.webdriver.remote.webelement',
        
        # === WEBDRIVER MANAGER ===
        'webdriver_manager',
        'webdriver_manager.chrome',
        'webdriver_manager.core',
        'webdriver_manager.utils',
        
        # === PLAYWRIGHT - MÓDULOS ESSENCIAIS RESTAURADOS ===
        'playwright',
        'playwright.sync_api',
        'playwright._impl',
        'playwright._impl._api_structures',
        'playwright._impl._browser',           # ✅ RESTAURADO - era necessário
        'playwright._impl._browser_context',   # ✅ RESTAURADO - era necessário  
        'playwright._impl._browser_type',      # ✅ RESTAURADO - era necessário
        'playwright._impl._connection',
        'playwright._impl._element_handle',
        'playwright._impl._errors',
        'playwright._impl._frame',
        'playwright._impl._helper',
        'playwright._impl._network',
        'playwright._impl._page',
        'playwright._impl._sync_base',
        'playwright._impl._transport',
        
        # === EXCEL ===
        'openpyxl',
        'openpyxl.workbook',
        'openpyxl.worksheet',
        'pandas',
        'pandas.io.excel',
        
        # === ÁUDIO ===
        'pygame',
        'pygame.mixer',
        
        # === MÓDULOS PADRÃO ===
        'json',
        'csv',
        'time',
        'pathlib',
        
        # === MÓDULOS DO PROJETO ===
        'qtgo_automation',
        'add_vehicle',
        'remove_vehicle', 
        'remove_billing',
        'SetupAutomation.main',
        'SetupAutomation.config',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    # === EXCLUIR APENAS BROWSERS/BINÁRIOS DO EXECUTÁVEL ===
    excludes=[
        # Não excluir módulos Python essenciais!
        # Apenas evitar binários grandes se possível
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='JARVIS',
    debug=False,
    bootloader_ignore_signals=False,
    strip=True,        # ✅ Otimização: remove símbolos debug
    upx=True,          # ✅ Compressão UPX ativada
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
)
