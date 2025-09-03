"""
PATCH para SetupAutomation - Usa Chromium portátil incluído no executável
Adicione este código no início do seu arquivo SetupAutomation/main.py
"""
import os
import sys
from pathlib import Path

def configurar_chromium_portatil():
    """Configura Playwright para usar Chromium portátil incluído no executável"""
    
    # Detecta se está rodando como executável
    if getattr(sys, 'frozen', False):
        # Rodando como executável
        base_path = Path(sys._MEIPASS)
    else:
        # Rodando como script Python normal
        base_path = Path(__file__).parent.parent
    
    # Caminho do Chromium portátil
    chromium_path = base_path / "chromium_portable"
    
    if chromium_path.exists():
        # Procura pelo executável do Chrome
        chrome_exe = None
        for pattern in ["chrome.exe", "*/chrome.exe", "*/Application/chrome.exe"]:
            chrome_files = list(chromium_path.glob(pattern))
            if chrome_files:
                chrome_exe = chrome_files[0]
                break
        
        if chrome_exe and chrome_exe.exists():
            print(f"✅ Usando Chromium portátil: {chrome_exe}")
            
            # Define variáveis de ambiente para Playwright
            os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(chromium_path)
            
            return str(chrome_exe)
    
    print("⚠️  Chromium portátil não encontrado - usando browser do sistema")
    return None

# === MODIFIQUE SEU CÓDIGO PLAYWRIGHT ASSIM: ===

def criar_browser_corrigido():
    """Versão corrigida que usa Chromium portátil se disponível"""
    from playwright.sync_api import sync_playwright
    
    # Configura Chromium portátil
    chrome_path = configurar_chromium_portatil()
    
    playwright = sync_playwright().start()
    
    if chrome_path:
        # Usa Chromium portátil
        browser = playwright.chromium.launch(
            executable_path=chrome_path,
            headless=False  # ou True conforme necessário
        )
    else:
        # Fallback para browser do sistema
        try:
            browser = playwright.chromium.launch(headless=False)
        except Exception as e:
            print(f"❌ Erro Playwright: {e}")
            print("💡 Instale Chrome ou use automações Selenium (opções 1-4)")
            return None, None
    
    return playwright, browser

# === EXEMPLO DE USO NO SEU CÓDIGO: ===
"""
# Substitua esta linha:
# browser = playwright.chromium.launch()

# Por esta:
playwright, browser = criar_browser_corrigido()
if not browser:
    return  # Sai da função se não conseguir criar browser
"""
