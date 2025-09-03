"""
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
