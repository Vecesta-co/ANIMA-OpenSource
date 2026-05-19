# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

__version__ = "0.1.0"

def _print_banner():
    banner = r"""
    \033[38;5;44m
       _   _   _  ___ __  __   _      ___  ____  
      /_\ | \ | ||_ _|  \/  | /_\    / _ \/ ___| 
     / _ \|  \| | | || |\/| |/ _ \  | | | \___ \ 
    / ___ \ |\  | | || |  | / ___ \ | |_| |___) |
   /_/   \_\_| \_|___|_|  |_/_/   \_\ \___/|____/ 
                                                  
    Affective Neural Intelligence & Multimodal Architecture
    Constructed and Owned by Vecêstá.co
    \033[0m
    """
    print(banner)

_print_banner()

# Re-exporting core components
from anima.config import AnimaConfig
# Future exports will go here as they are created
# from anima.core.pipeline import AnimaPipeline
