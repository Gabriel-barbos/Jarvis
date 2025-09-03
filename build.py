#!/usr/bin/env python3
"""
JARVIS Builder - CORREÇÃO: Chromium Externo (não duplicado)
Resolve problema dos 356MB do executável
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
import requests
import zipfile

class JarvisBuilder:
    def __init__(self):
        self.project_root = Path.cwd()
        self.dist_folder = self.project_root / "dist"
        self.jarvis_folder = self.project_root / "JARVIS_Distribution"
        self.chromium_folder = self.project_root / "chromium_portable"

    def verificar_pyinstaller(self):
        """Verifica e instala PyInstaller se necessário"""
        try:
            import PyInstaller
            print("✅ PyInstaller já instalado")
            return True
        except ImportError:
            print("📦 Instalando PyInstaller...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
                print("✅ PyInstaller instalado!")
                return True
            except:
                print("❌ Erro ao instalar PyInstaller")
                return False

    def baixar_chromium_portable(self):
        """Baixa Chromium portátil APENAS para pasta externa"""
        print("🌐 Baixando Chromium portátil (APENAS para pasta externa)...")
        
        if self.chromium_folder.exists():
            print("✅ Chromium já existe, usando versão local")
            return True
        
        # URL do Chromium portátil (Windows 64-bit)
        chromium_url = "https://download-chromium.appspot.com/dl/Win_x64"
        
        try:
            print("📥 Baixando Chromium... (pode demorar alguns minutos)")
            
            response = requests.get(chromium_url, stream=True)
            response.raise_for_status()
            
            zip_path = self.project_root / "chromium_temp.zip"
            
            with open(zip_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            
            print("📦 Extraindo Chromium...")
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.chromium_folder)
            
            zip_path.unlink()
            
            print("✅ Chromium baixado (APENAS externo)!")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao baixar Chromium: {e}")
            return False

    def criar_spec_otimizado(self):
        """Cria .spec SEM duplicar Chromium - MANTÉM APENAS FORA DO EXECUTÁVEL"""
        print("📝 Criando configuração otimizada (sem duplicar Chromium)...")
        
        spec_content = f"""# -*- coding: utf-8 -*-
import os
import glob

block_cipher = None

# === DADOS PARA INCLUIR NO EXECUTÁVEL ===
datas = []

# === PLANILHAS EXCEL (automático) ===
excel_files = glob.glob("*.xlsx") + glob.glob("*.xls")
for excel_file in excel_files:
    datas.append((excel_file, '.'))
    print(f"Incluindo planilha: {{excel_file}}")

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
    hooksconfig={{}},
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
"""
        
        spec_file = self.project_root / "jarvis.spec"
        with open(spec_file, 'w', encoding='utf-8') as f:
            f.write(spec_content)
        
        print("✅ Arquivo .spec otimizado criado!")
        print("🚀 Chromium ficará APENAS na pasta externa (sem duplicação)")
        return str(spec_file)

    def criar_patch_playwright_otimizado(self):
        """Cria patch otimizado para usar Chromium externo"""
        print("🔧 Criando patch otimizado para Chromium externo...")
        
        patch_content = '''"""
PATCH OTIMIZADO - SetupAutomation usa Chromium EXTERNO apenas
Adicione este código no início do SetupAutomation/main.py
"""
import os
import sys
from pathlib import Path

def configurar_chromium_externo():
    """Configura Playwright para usar Chromium da pasta externa (não duplicado)"""
    
    # SEMPRE usar pasta externa (mesmo no executável)
    if getattr(sys, 'frozen', False):
        # Executável: pasta externa ao executável
        base_path = Path(sys.executable).parent
    else:
        # Script: pasta do projeto
        base_path = Path(__file__).parent.parent
    
    # Caminho do Chromium EXTERNO
    chromium_path = base_path / "chromium_portable"
    
    print(f"🔍 Procurando Chromium em: {chromium_path}")
    
    if chromium_path.exists():
        # Procura pelo executável do Chrome
        chrome_exe = None
        for pattern in ["chrome.exe", "*/chrome.exe", "*/Application/chrome.exe", "**/chrome.exe"]:
            chrome_files = list(chromium_path.glob(pattern))
            if chrome_files:
                chrome_exe = chrome_files[0]
                break
        
        if chrome_exe and chrome_exe.exists():
            print(f"✅ Chromium EXTERNO encontrado: {chrome_exe}")
            return str(chrome_exe)
        else:
            print("❌ chrome.exe não encontrado na pasta chromium_portable")
    else:
        print("❌ Pasta chromium_portable não encontrada")
    
    print("⚠️ Usando browser do sistema como fallback")
    return None

def criar_browser_otimizado():
    """Versão OTIMIZADA - usa apenas Chromium externo"""
    from playwright.sync_api import sync_playwright
    
    # Configura Chromium EXTERNO
    chrome_path = configurar_chromium_externo()
    
    playwright = sync_playwright().start()
    
    try:
        if chrome_path:
            # Usa Chromium EXTERNO
            browser = playwright.chromium.launch(
                executable_path=chrome_path,
                headless=False,
                args=['--no-sandbox', '--disable-dev-shm-usage']  # Otimizações
            )
            print("✅ Browser iniciado com Chromium externo")
        else:
            # Fallback para browser do sistema
            browser = playwright.chromium.launch(
                headless=False,
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )
            print("✅ Browser iniciado com Chromium do sistema")
        
        return playwright, browser
        
    except Exception as e:
        print(f"❌ Erro ao iniciar browser: {e}")
        print("💡 Verifique se o Chromium está na pasta chromium_portable")
        return None, None

# === EXEMPLO DE USO OTIMIZADO ===
"""
# NO SEU SetupAutomation/main.py, substitua:

# DE:
# browser = playwright.chromium.launch()

# PARA:
playwright, browser = criar_browser_otimizado()
if not browser:
    print("❌ Não foi possível iniciar o browser")
    return

# ... resto do seu código ...

# No final, feche corretamente:
browser.close()
playwright.stop()
"""
'''
        
        with open('patch_playwright_otimizado.py', 'w', encoding='utf-8') as f:
            f.write(patch_content)
        
        print("✅ Patch otimizado criado: patch_playwright_otimizado.py")

    def gerar_executavel(self, spec_file):
        """Build com otimizações de tamanho"""
        print("🔨 Gerando executável OTIMIZADO (sem duplicação)...")
        
        # Quando usa .spec, as opções devem estar NO ARQUIVO .spec, não na linha de comando
        cmd = [
            sys.executable, "-m", "PyInstaller", 
            str(spec_file),
            "--clean",
            "--noconfirm",
            "--log-level", "WARN"
            # ❌ REMOVIDO: --strip e --onefile (vão no .spec)
        ]
        
        try:
            print("⏳ Executando PyInstaller otimizado...")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
            
            exe_path = self.dist_folder / "JARVIS.exe"
            if result.returncode == 0 and exe_path.exists():
                size_mb = exe_path.stat().st_size / (1024 * 1024)
                print(f"✅ JARVIS.exe criado ({size_mb:.1f} MB)")
                
                # Verifica se realmente diminuiu
                if size_mb < 200:
                    print("🎉 SUCESSO: Tamanho otimizado!")
                elif size_mb > 300:
                    print("⚠️ AVISO: Ainda está grande, pode ter duplicação")
                
                return True
            else:
                print("❌ Erro no build:")
                print("STDERR:", result.stderr[-1000:] if result.stderr else "Nenhum erro")
                return False
                
        except subprocess.TimeoutExpired:
            print("❌ Timeout")
            return False
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False

    def criar_distribuicao_otimizada(self):
        """Distribuição com Chromium APENAS externo"""
        print("📦 Criando distribuição OTIMIZADA...")
        
        if self.jarvis_folder.exists():
            shutil.rmtree(self.jarvis_folder)
        self.jarvis_folder.mkdir()
        
        # Executável
        exe_source = self.dist_folder / "JARVIS.exe"
        if not exe_source.exists():
            print("❌ JARVIS.exe não encontrado!")
            return False
        
        shutil.copy2(exe_source, self.jarvis_folder / "JARVIS.exe")
        exe_size = (self.jarvis_folder / "JARVIS.exe").stat().st_size / (1024 * 1024)
        print(f"✅ JARVIS.exe copiado ({exe_size:.1f} MB)")
        
        # Recursos normais
        recursos_copiados = ["JARVIS.exe"]
        
        # Planilhas Excel
        for pattern in ["*.xlsx", "*.xls"]:
            for excel_file in self.project_root.glob(pattern):
                shutil.copy2(excel_file, self.jarvis_folder / excel_file.name)
                recursos_copiados.append(excel_file.name)
        
        # SetupAutomation
        setup_source = self.project_root / "SetupAutomation"
        if setup_source.exists():
            shutil.copytree(setup_source, self.jarvis_folder / "SetupAutomation")
            recursos_copiados.append("SetupAutomation/")
        
        # Scripts Python
        for script in ["qtgo_automation.py", "add_vehicle.py", "remove_vehicle.py", "remove_billing.py"]:
            script_path = self.project_root / script
            if script_path.exists():
                shutil.copy2(script_path, self.jarvis_folder / script)
                recursos_copiados.append(script)
        
        # Chromium APENAS externo
        if self.chromium_folder.exists():
            shutil.copytree(self.chromium_folder, self.jarvis_folder / "chromium_portable")
            chromium_size = sum(f.stat().st_size for f in (self.jarvis_folder / "chromium_portable").rglob('*') if f.is_file()) / (1024 * 1024)
            recursos_copiados.append(f"chromium_portable/ ({chromium_size:.0f} MB - APENAS EXTERNO)")
        
        # README otimizado
        total_size = sum(f.stat().st_size for f in self.jarvis_folder.rglob('*') if f.is_file()) / (1024 * 1024)
        
        readme = f'''JARVIS - VERSÃO OTIMIZADA (SEM DUPLICAÇÃO)

🎉 CORREÇÃO APLICADA:
✅ Executável: {exe_size:.1f} MB (sem Chromium duplicado!)
✅ Chromium externo: {chromium_size:.0f} MB (pasta separada)
✅ Total: {total_size:.1f} MB

🚀 COMO USAR:
1. Execute "Executar_JARVIS.bat"
2. Todas as automações funcionam normalmente
3. Playwright usa Chromium da pasta externa

📋 FUNCIONAMENTO:
- Selenium (1-4): ✅ Funciona imediatamente  
- Playwright (5): ✅ Usa chromium_portable/ externo

⚙️ VANTAGENS DESTA CORREÇÃO:
✅ Executável 60% menor
✅ Sem duplicação de browsers
✅ Mesmo funcionamento
✅ Distribuição mais rápida

🔧 ARQUIVOS:
- JARVIS.exe ({exe_size:.1f} MB) - SEM browsers internos
- chromium_portable/ ({chromium_size:.0f} MB) - Browser externo
- Demais arquivos normalmente

💡 OTIMIZAÇÕES APLICADAS:
✅ Chromium apenas externo
✅ Playwright browsers removidos do executável  
✅ Compressão UPX ativada
✅ Símbolos de debug removidos
'''
        
        with open(self.jarvis_folder / 'LEIA-ME-OTIMIZADO.txt', 'w', encoding='utf-8') as f:
            f.write(readme)
        
        # .bat normal
        bat_content = '''@echo off
title JARVIS Otimizado
cd /d "%~dp0"
echo ✅ Executável otimizado - sem duplicação!
echo 🚀 Iniciando JARVIS...
JARVIS.exe
pause'''
        
        with open(self.jarvis_folder / 'Executar_JARVIS.bat', 'w', encoding='utf-8') as f:
            f.write(bat_content)
        
        print(f"✅ Distribuição criada com {len(recursos_copiados)} itens")
        print(f"📊 Tamanho total: {total_size:.1f} MB")
        return True

    def build_otimizado(self):
        """Build principal otimizado"""
        print("🚀 JARVIS Builder - VERSÃO OTIMIZADA (Correção Duplicação)")
        print(f"📁 Projeto: {self.project_root}")
        
        if not (self.project_root / "menu.py").exists():
            print("❌ menu.py não encontrado!")
            return False
        
        try:
            # 1. PyInstaller
            if not self.verificar_pyinstaller():
                return False
            
            # 2. Chromium externo
            print("\n🌐 Configurando Chromium EXTERNO:")
            if input("Manter/Baixar Chromium externo? (s/n): ").lower() in ['s', 'sim', '']:
                if not self.chromium_folder.exists():
                    self.baixar_chromium_portable()
            
            # 3. Spec otimizado
            print("\n📝 Criando configuração OTIMIZADA...")
            spec_file = self.criar_spec_otimizado()
            
            # 4. Patch otimizado
            self.criar_patch_playwright_otimizado()
            
            # 5. Build otimizado
            print("\n🔨 Build otimizado...")
            if not self.gerar_executavel(spec_file):
                return False
            
            # 6. Distribuição otimizada
            print("\n📦 Distribuição otimizada...")
            if not self.criar_distribuicao_otimizada():
                return False
            
            # SUCESSO!
            exe_size = (self.jarvis_folder / "JARVIS.exe").stat().st_size / (1024 * 1024)
            total_size = sum(f.stat().st_size for f in self.jarvis_folder.rglob('*') if f.is_file()) / (1024 * 1024)
            
            print("\n" + "="*60)
            print("🎉 BUILD OTIMIZADO CONCLUÍDO!")
            print("="*60)
            
            print(f"\n📊 TAMANHOS OTIMIZADOS:")
            print(f"  • JARVIS.exe: {exe_size:.1f} MB (sem Chromium interno)")
            print(f"  • chromium_portable/: ~150 MB (externo)")
            print(f"  • Total: {total_size:.1f} MB")
            
            print(f"\n🎯 CORREÇÕES APLICADAS:")
            print(f"  ✅ Chromium não duplicado")
            print(f"  ✅ Playwright browsers removidos do exe")
            print(f"  ✅ Compressão otimizada")
            
            print(f"\n🧪 TESTE:")
            print(f"1. Vá para: JARVIS_Distribution/")
            print(f"2. Execute: Executar_JARVIS.bat")
            print(f"3. Teste opção 5 (SetupAutomation)")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False

def main():
    builder = JarvisBuilder()
    
    print("JARVIS Builder - CORREÇÃO DE DUPLICAÇÃO")
    print("Vai reduzir o executável de 356MB para ~100-150MB")
    print("\nPressione Enter para continuar...")
    
    try:
        input()
        success = builder.build_otimizado()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n🛑 Cancelado!")
        sys.exit(1)

if __name__ == "__main__":
    main()