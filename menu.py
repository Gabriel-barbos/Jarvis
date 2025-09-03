import os
import sys
import time
import threading
from pathlib import Path
import traceback
from datetime import datetime
import random
import math

# Importação para reprodução de áudio
try:
    import pygame
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False

class AudioManager:
    """Gerenciador de áudio do JARVIS"""
    
    def __init__(self):
        self.enabled = False
        self.sounds = {}
        
        if AUDIO_AVAILABLE:
            try:
                pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
                pygame.mixer.init()
                
                possible_paths = [
                    Path(__file__).parent / 'sounds',
                    Path.cwd() / 'sounds',
                    Path(sys.executable).parent / 'sounds',
                ]
                
                sounds_folder = None
                for path in possible_paths:
                    if path.exists() and path.is_dir():
                        sounds_folder = path
                        break
                
                if sounds_folder:
                    self.sounds = {
                        'menu_open': sounds_folder / 'menu_open.mp3',
                        'selection': sounds_folder / 'selection.mp3'
                    }
                    
                    sounds_found = 0
                    for sound_name, path in self.sounds.items():
                        if path.exists():
                            sounds_found += 1
                        else:
                            print(f"⚠️ Som não encontrado: {path}")
                    
                    if sounds_found > 0:
                        self.enabled = True
                        print(f"✅ Sistema de áudio ativo ({sounds_found}/2 sons)")
                    else:
                        print("⚠️ Nenhum arquivo de som encontrado")
                else:
                    print("⚠️ Pasta 'sounds' não encontrada")
                    
            except Exception as e:
                print(f"⚠️ Erro ao inicializar áudio: {e}")
                self.enabled = False
        else:
            print("⚠️ pygame não disponível - instale com: pip install pygame")
    
    def play_sound(self, sound_name):
        """Reproduz um som específico"""
        if not self.enabled or sound_name not in self.sounds:
            return
        
        try:
            sound_path = self.sounds[sound_name]
            if sound_path.exists():
                pygame.mixer.stop()
                sound = pygame.mixer.Sound(str(sound_path))
                sound.play()
        except Exception as e:
            print(f"❌ Erro ao reproduzir som {sound_name}: {e}")
            self.enabled = False

class Colors:
    """Cores ANSI para terminal"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Cores básicas
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Cores brilhantes
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Cores especiais
    NEON_BLUE = '\033[38;5;51m'
    NEON_GREEN = '\033[38;5;46m'
    ELECTRIC_BLUE = '\033[38;5;27m'
    ORANGE = '\033[38;5;208m'
    GOLD = '\033[38;5;220m'
    PURPLE = '\033[38;5;129m'
    PINK = '\033[38;5;201m'

class JarvisInterface:
    """Interface redesenhada do JARVIS"""
    
    def __init__(self):
        self.audio_manager = AudioManager()
        self.initialization_sound_played = False
        self.matrix_chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"
    
    def clear_screen(self):
        """Limpa a tela"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def animate_text(self, text, delay=0.02):
        """Animação de texto caractere por caractere"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    
    def display_jarvis_logo(self):
        """Exibe o letreiro JARVIS com animação de matrix aprimorada"""
        logo_lines = [
            "     ██╗  █████╗  ██████╗  ██╗   ██╗  ██╗  ███████╗",
            "     ██║ ██╔══██╗ ██╔══██╗ ██║   ██║  ██║  ██╔════╝",
            "     ██║ ███████║ ██████╔╝ ██║   ██║  ██║  ███████╗", 
            "██   ██║ ██╔══██║ ██╔══██╗ ╚██╗ ██╔╝  ██║  ╚════██║",
            "╚█████╔╝ ██║  ██║ ██║  ██║  ╚████╔╝   ██║  ███████║",
            " ╚════╝  ╚═╝  ╚═╝ ╚═╝  ╚═╝   ╚═══╝    ╚═╝  ╚══════╝"
        ]
        
        colors = [Colors.NEON_BLUE, Colors.ELECTRIC_BLUE, Colors.BRIGHT_CYAN, 
                 Colors.CYAN, Colors.BRIGHT_BLUE, Colors.BLUE]
        
        # Efeito matrix mais elaborado
        for matrix_cycle in range(5):
            # Limpa a área se não for a primeira iteração
            if matrix_cycle > 0:
                print(f"\033[{len(logo_lines)}A", end='')
            
            for line_idx, original_line in enumerate(logo_lines):
                matrix_line = ""
                
                for char_idx, char in enumerate(original_line):
                    if char in "█╗║╔╚═╝":
                        # Caracteres matrix com diferentes intensidades
                        if matrix_cycle < 3:
                            # Primeiros ciclos: matrix puro
                            matrix_char = random.choice(self.matrix_chars)
                            matrix_line += f"{Colors.NEON_GREEN}{matrix_char}{Colors.RESET}"
                        elif matrix_cycle == 3:
                            # Transição: mix de matrix e caracteres reais
                            if random.random() < 0.4:  # 40% chance de mostrar o char real
                                matrix_line += f"{colors[line_idx % len(colors)]}{char}{Colors.RESET}"
                            else:
                                matrix_char = random.choice(self.matrix_chars)
                                matrix_line += f"{Colors.BRIGHT_GREEN}{matrix_char}{Colors.RESET}"
                        else:
                            # Último ciclo: quase tudo real
                            if random.random() < 0.9:  # 90% chance de mostrar o char real
                                matrix_line += f"{colors[line_idx % len(colors)]}{char}{Colors.RESET}"
                            else:
                                matrix_char = random.choice(self.matrix_chars)
                                matrix_line += f"{Colors.DIM}{Colors.GREEN}{matrix_char}{Colors.RESET}"
                    else:
                        # Espaços e outros caracteres permanecem inalterados
                        matrix_line += char
                
                print(matrix_line)
            
            # Velocidade variável do efeito
            if matrix_cycle < 2:
                time.sleep(0.15)
            elif matrix_cycle == 2:
                time.sleep(0.12)
            else:
                time.sleep(0.08)
        
        # Finalização: logo completo e limpo
        print(f"\033[{len(logo_lines)}A", end='')
        for i, line in enumerate(logo_lines):
            print(f"{colors[i % len(colors)]}{line}{Colors.RESET}")
            time.sleep(0.05)
    
    def display_subtitle(self):
        """Exibe o subtítulo do JARVIS"""
        subtitle = "Just a Rather Very Intelligent System"
        print(f"\n{' ' * 12}{Colors.GOLD}{Colors.BOLD}{subtitle}{Colors.RESET}")
    

    
    def display_menu_options(self):
        """Exibe as opções do menu de forma compacta"""
        print(f"\n{Colors.BRIGHT_CYAN}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}                 🎯 CENTRO DE CONTROLE 🎯                 {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}╠════════════════════════════════════════════════════════╣{Colors.RESET}")
        
        options = [
            ("1", "🚀", "Solicitar Desinstalaçao do QTGO", Colors.NEON_GREEN),
            ("2", "🚗", "Adicionar Veículo no Grupo", Colors.BRIGHT_BLUE),
            ("3", "💳", "Desativar contratos no Billing", Colors.BRIGHT_MAGENTA),
            ("4", "🗑️", "Remover Veículo do Grupo", Colors.BRIGHT_RED),
            ("5", "⚙️", "Setup Automatico", Colors.ORANGE)
        ]
        
        for num, emoji, desc, color in options:
            print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  [{Colors.BRIGHT_WHITE}{num}{Colors.RESET}] {emoji}  {color}{desc:<25}{Colors.RESET}                   {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        
        print(f"{Colors.BRIGHT_CYAN}╠════════════════════════════════════════════════════════╣{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  [{Colors.BRIGHT_RED}0{Colors.RESET}] 🚪  {Colors.BRIGHT_RED}Sair do Sistema{Colors.RESET}                               {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}╚════════════════════════════════════════════════════════╝{Colors.RESET}")
    
    def get_user_input(self):
        """Captura entrada do usuário"""
        print(f"\n{Colors.BRIGHT_CYAN}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET} {Colors.BRIGHT_CYAN}❯{Colors.RESET} Digite sua opção (0-5):                              {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        
        while True:
            try:
                choice = input(f"{Colors.BRIGHT_CYAN}║{Colors.RESET} {Colors.BRIGHT_CYAN}▶{Colors.RESET} ").strip()
                
                if choice in ['0', '1', '2', '3', '4', '5']:
                    print(f"{Colors.BRIGHT_CYAN}╚════════════════════════════════════════════════════════╝{Colors.RESET}")
                    
                    if choice != '0':
                        self.audio_manager.play_sound('selection')
                        print(f"\n{Colors.NEON_GREEN}  ✓ Opção {choice} selecionada - Iniciando processo...{Colors.RESET}")
                        time.sleep(0.5)
                    return choice
                else:
                    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET} {Colors.BRIGHT_RED}❌ Opção inválida! Digite 0-5{Colors.RESET}                        {Colors.BRIGHT_CYAN}║{Colors.RESET}")
                    
            except (KeyboardInterrupt, EOFError):
                print(f"\n{Colors.BRIGHT_CYAN}║{Colors.RESET} {Colors.BRIGHT_YELLOW}⚠️ Operação cancelada pelo usuário{Colors.RESET}                   {Colors.BRIGHT_CYAN}║{Colors.RESET}")
                print(f"{Colors.BRIGHT_CYAN}╚════════════════════════════════════════════════════════╝{Colors.RESET}")
                return '0'
    
    def show_main_interface(self, play_sound=True):
        """Exibe a interface principal completa"""
        self.clear_screen()
        
        # Reproduz som apenas na primeira vez
        if play_sound and not self.initialization_sound_played:
            self.audio_manager.play_sound('menu_open')
            self.initialization_sound_played = True
        
        # Status do sistema
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"\n{Colors.DIM}  JARVIS v2.0 • {current_time} • Sistema Online{Colors.RESET}\n")
        
        # Logo JARVIS com efeito matrix
        self.display_jarvis_logo()
        
        # Subtítulo
        self.display_subtitle()
        
        print()  # Espaço antes do menu
        
        # Menu de opções
        self.display_menu_options()
    
    def show_loading(self, message, duration=1.5):
        """Animação de loading"""
        frames = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        end_time = time.time() + duration
        
        while time.time() < end_time:
            for frame in frames:
                if time.time() >= end_time:
                    break
                print(f'\r{Colors.BRIGHT_CYAN}{frame}{Colors.RESET} {message}...', 
                      end='', flush=True)
                time.sleep(0.1)
        
        print(f'\r{Colors.NEON_GREEN}✓{Colors.RESET} {message} - Concluído!')
        time.sleep(0.3)
    
    def show_exit_screen(self):
        """Tela de saída do sistema"""
        self.clear_screen()
        
        print(f"\n{Colors.BRIGHT_BLUE}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}║{Colors.RESET}                🤖 ENCERRANDO JARVIS                   {Colors.BRIGHT_BLUE}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}╚════════════════════════════════════════════════════════╝{Colors.RESET}\n")
        
        # Simulação de shutdown
        steps = [
            "Salvando configurações do sistema",
            "Fechando módulos de automação",
            "Desconectando interfaces",
            "Finalizando processos ativos"
        ]
        
        for step in steps:
            self.show_loading(step, 0.8)
        
        print(f"\n{Colors.BRIGHT_BLUE}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}║{Colors.RESET}  {Colors.NEON_GREEN}✨ Obrigado por usar o JARVIS!{Colors.RESET}                      {Colors.BRIGHT_BLUE}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}║{Colors.RESET}  {Colors.BRIGHT_CYAN}🛡️ Sistema desconectado com segurança{Colors.RESET}                {Colors.BRIGHT_BLUE}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}║{Colors.RESET}  {Colors.GOLD}👋 Até a próxima missão, Comandante!{Colors.RESET}               {Colors.BRIGHT_BLUE}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_BLUE}╚════════════════════════════════════════════════════════╝{Colors.RESET}\n")
        
        time.sleep(1.5)

class ModernJarvis:
    """Classe principal do JARVIS redesenhado"""
    
    def __init__(self):
        self.interface = JarvisInterface()
    
    def execute_automation(self, automation_func, automation_name):
        """Executa uma automação com feedback visual"""
        try:    
            self.interface.clear_screen()
            
            print(f"\n{Colors.BRIGHT_BLUE}{'═' * 50}{Colors.RESET}")
            print(f"{Colors.BRIGHT_WHITE}     🚀 EXECUTANDO AUTOMAÇÃO     {Colors.RESET}")
            print(f"{Colors.BRIGHT_BLUE}{'═' * 50}{Colors.RESET}\n")
            
            # Loading steps
            self.interface.show_loading("Inicializando módulos", 1.0)
            self.interface.show_loading(f"Preparando {automation_name}", 0.8)
            
            print(f"\n{Colors.NEON_GREEN}▶ Executando: {automation_name}{Colors.RESET}\n")
            
            # Executa a automação
            automation_func()
            
            print(f"\n{Colors.NEON_GREEN}✅ {automation_name} executado com sucesso!{Colors.RESET}")
            
        except ImportError as e:
            print(f"{Colors.BRIGHT_RED}❌ Erro de importação: {str(e)}{Colors.RESET}")
            print(f"{Colors.BRIGHT_YELLOW}💡 Verifique se todos os módulos estão instalados{Colors.RESET}")
            
        except Exception as e:
            print(f"{Colors.BRIGHT_RED}❌ Erro crítico: {str(e)}{Colors.RESET}")
            traceback.print_exc()
        
        # Aguarda confirmação
        print(f"\n{Colors.BRIGHT_CYAN}╔════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET} {Colors.DIM}Pressione Enter para retornar ao menu principal...{Colors.RESET}     {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        input(f"{Colors.BRIGHT_CYAN}╚════════════════════════════════════════════════════════╝{Colors.RESET}\n")
    
    def run(self):
        """Loop principal do sistema"""
        # Mapeamento das automações
        automations = {
            '1': (import_qtgo_automation, 'QTGO Automation'),
            '2': (import_add_vehicle, 'Adicionar Veículo'),
            '3': (import_remove_billing, 'Remover Cobrança'),
            '4': (import_remove_vehicle, 'Remover Veículo'),
            '5': (import_setup_automation, 'Setup Automation')
        }
        
        while True:
            # Mostra interface principal
            self.interface.show_main_interface()
            
            # Captura escolha do usuário
            choice = self.interface.get_user_input()
            
            if choice == '0':
                self.interface.show_exit_screen()
                break
            elif choice in automations:
                automation_func, automation_name = automations[choice]
                self.execute_automation(automation_func, automation_name)

# FUNÇÕES DE IMPORTAÇÃO (mantidas do código original)
def import_qtgo_automation():
    try:
        import qtgo_automation
        if hasattr(qtgo_automation, 'main'):
            qtgo_automation.main()
        elif hasattr(qtgo_automation, '__main__'):
            exec(open('qtgo_automation.py').read())
        else:
            print(f"{Colors.BRIGHT_YELLOW}⚠️ qtgo_automation.py não tem função main() definida{Colors.RESET}")
            exec(compile(open('qtgo_automation.py', "rb").read(), 'qtgo_automation.py', 'exec'))
    except Exception as e:
        raise e

def import_add_vehicle():
    try:
        import add_vehicle
        if hasattr(add_vehicle, 'main'):
            add_vehicle.main()
        else:
            exec(compile(open('add_vehicle.py', "rb").read(), 'add_vehicle.py', 'exec'))
    except Exception as e:
        raise e

def import_remove_billing():
    try:
        import remove_billing
        if hasattr(remove_billing, 'main'):
            remove_billing.main()
        else:
            exec(compile(open('remove_billing.py', "rb").read(), 'remove_billing.py', 'exec'))
    except Exception as e:
        raise e

def import_remove_vehicle():
    try:
        import remove_vehicle
        if hasattr(remove_vehicle, 'main'):
            remove_vehicle.main()
        else:
            exec(compile(open('remove_vehicle.py', "rb").read(), 'remove_vehicle.py', 'exec'))
    except Exception as e:
        raise e

def import_setup_automation():
    try:
        setup_path = Path(__file__).parent / 'SetupAutomation'
        if str(setup_path) not in sys.path:
            sys.path.insert(0, str(setup_path))
        
        from SetupAutomation import main as setup_main
        setup_main.main()
    except ImportError:
        try:
            setup_file = Path(__file__).parent / 'SetupAutomation' / 'main.py'
            if setup_file.exists():
                exec(compile(open(setup_file, "rb").read(), str(setup_file), 'exec'))
            else:
                raise FileNotFoundError("SetupAutomation/main.py não encontrado")
        except Exception as e:
            raise e
    except Exception as e:
        raise e

def main():
    """Função principal"""
    jarvis = ModernJarvis()
    jarvis.run()

if __name__ == "__main__":
    try:
        # Verificação inicial
        if not AUDIO_AVAILABLE:
            print(f"{Colors.BRIGHT_YELLOW}⚠️ pygame não instalado. Sons desabilitados.{Colors.RESET}")
            print(f"{Colors.BRIGHT_CYAN}💡 Para habilitar sons: pip install pygame{Colors.RESET}")
            time.sleep(1)
        
        main()
        
    except KeyboardInterrupt:
        print(f"\n{Colors.BRIGHT_YELLOW}⚠️ Sistema interrompido pelo usuário{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}👋 JARVIS desconectado com segurança!{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.BRIGHT_RED}❌ Erro crítico: {str(e)}{Colors.RESET}")
        traceback.print_exc()