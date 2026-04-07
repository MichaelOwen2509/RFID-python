from smartcard.CardMonitoring import CardMonitor, CardObserver
from smartcard.util import toHexString
import time

from enviar_servidor import enviar_servidor

class ObservadorDeCartao(CardObserver):
    def __init__(self):
        # Trava para o cache fantasma do Zorin OS/Leitor ao iniciar
        self.ignorar_cache_inicial = True
        
        # Variáveis para evitar o "metralhamento" do servidor (Debounce)
        self.ultimo_uid_lido = None
        self.tempo_ultima_leitura = 0

    def update(self, observable, actions):
        (addedcards, removedcards) = actions

        # Evita a leitura fantasma de um cartão que já estava no leitor antes de rodar o script
        if self.ignorar_cache_inicial:
            self.ignorar_cache_inicial = False
            return 

        # Quando um cartão se aproxima
        for card in addedcards:
            try:
                conexao = card.createConnection()
                conexao.connect()
                
                comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
                resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

                # 144 (0x90) significa "Sucesso" na linguagem de Smartcards
                if sw1 == 144 and sw2 == 0:
                    uid_hex = toHexString(resposta).replace(" ", "")
                    
                    tempo_atual = time.time()
                    
                    # Só envia se for um cartão DIFERENTE, 
                    # OU se já passaram 3 segundos desde a última leitura do mesmo cartão.
                    if uid_hex != self.ultimo_uid_lido or (tempo_atual - self.tempo_ultima_leitura) > 3:
                        print(f"\n[+] Cartão detectado! UID: {uid_hex}")
                        enviar_servidor(uid_hex)
                        
                        self.ultimo_uid_lido = uid_hex
                        self.tempo_ultima_leitura = tempo_atual
                    else:
                        print(f"\n[*] Cartão {uid_hex} mantido no leitor. Ignorando envio duplicado...")
                    
            except Exception as e:
                print(f"[-] Erro ao tentar ler o cartão: {e}")

        # Quando o cartão é afastado
        for card in removedcards:
            print("\n[*] Cartão retirado. Aguardando o próximo...")
            self.ultimo_uid_lido = None 

def ler_cartoes():
    print("[*] Iniciando leitura do sensor.")
    print("[*] Aguardando aproximação do cartão...")
    
    monitor = CardMonitor()
    observador = ObservadorDeCartao()
    monitor.addObserver(observador)

    try:
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n[!] Encerrando leitura a pedido do usuário...")
    finally:
        monitor.deleteObserver(observador)
        return False