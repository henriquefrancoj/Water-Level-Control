import time

try:
    from colorama import Fore, Style, init   # tenta importar a biblioteca colorama,
    init(autoreset=True)                     # e o inicializa, com reset automático
except ImportError:
    # Fallback caso colorama não esteja instalado, definindo uma classe sem cores
    class _ColorFallback:
        RED = YELLOW = GREEN = CYAN = BLUE = WHITE = ""
    # Fore e Style passam a ser as classe sem cores (evita que o código quebre)
    Fore = _ColorFallback()
    Style = _ColorFallback()
    def init(autoreset=False): pass          # função init "falsa" que não faz nada

# lista de mensagens para cada nível do reservatório
msg = [
    "Nível 1 - Muito baixo! Nível crítico.",
    "Nível 2 - Baixo! Atenção necessária.",
    "Nível 3 - Médio! Situação estável.",
    "Nível 4 - Alto! Monitorar constantemente.",
    "Nível 5 - Muito alto! Alerta de transbordo."
]

# Mapeamento de cores por nível do reservatório
cores = {
    1: Fore.RED,
    2: Fore.YELLOW,
    3: Fore.GREEN,
    4: Fore.CYAN,
    5: Fore.BLUE
}

# função para obter a cor
def cor_msg(waterLvl):
    # retorna a cor correspondente, ou branco se inválido
    return cores.get(waterLvl, Fore.WHITE)

# loop contínuo que simula o enchimento e esvaziamento
while True:
    # Enchendo
    for nivel_atual in range(1, 6):
        print(cor_msg(nivel_atual) + msg[nivel_atual - 1] + Style.RESET_ALL)
        time.sleep(2)  # aguarda 2 segundos entre cada nível

    # Esvaziando
    for nivel_atual in range(4, 0, -1):
        print(cor_msg(nivel_atual) + msg[nivel_atual - 1] + Style.RESET_ALL)
        time.sleep(2)
