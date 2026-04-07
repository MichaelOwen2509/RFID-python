from smartcard.CardMonitoring import CardMonitor, CardObserver
from smartcard.util import toHexString
import time

from enviar_servidor import enviar_servidor

# Criamos a classe do "Observador" que será avisada pelo Zorin OS
class ObservadorDeCartao(CardObserver):
    def __init__(self):
        # Criamos a nossa trava. Ela começa como Verdadeira (True)
        self.ignorar_cache_inicial = True

    def update(self, observable, actions):
        (addedcards, removedcards) = actions

        # Se for a PRIMEIRA vez que essa função é chamada (quando o app abre):
        if self.ignorar_cache_inicial:
            # Desativamos a trava para as próximas leituras
            self.ignorar_cache_inicial = False
            # E usamos o 'return' para cancelar a execução aqui mesmo, ignorando o cache
            return 

        # A partir da segunda vez (quando você realmente encostar um cartão), o código flui normalmente:
        for card in addedcards:
            try:
                conexao = card.createConnection()
                conexao.connect()
                
                comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
                resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

                if sw1 == 144 and sw2 == 0:
                    uid_hex = toHexString(resposta).replace(" ", "")
                    print(f"\n[+] Cartão detectado! UID: {uid_hex}")
                    
                    enviar_servidor(uid_hex)
                    
            except Exception as e:
                print(f"[-] Erro ao tentar ler o cartão: {e}")

        for card in removedcards:
            print("\n[*] Cartão retirado. Aguardando o próximo...")
    def update(self, observable, actions):
        (addedcards, removedcards) = actions

        # Quando um cartão é APROXIMADO fisicamente do ACR122U
        for card in addedcards:
            try:
                conexao = card.createConnection()
                conexao.connect()
                
                # Comando APDU padrão para pegar o UID
                comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
                resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

                if sw1 == 144 and sw2 == 0: # 144 é o 0x90 em decimal (Sucesso)
                    uid_hex = toHexString(resposta).replace(" ", "")
                    print(f"\n[+] Cartão detectado! UID: {uid_hex}")
                    
                    # Dispara para o seu servidor Flask na nuvem/rede local
                    enviar_servidor(uid_hex)
                    
            except Exception as e:
                print(f"[-] Erro ao tentar ler o cartão: {e}")

        # Quando o cartão é REMOVIDO do leitor
        for card in removedcards:
            print("\n[*] Cartão retirado. Aguardando o próximo...")

def ler_cartoes():
    print("[*] Iniciando o serviço PC/SC do leitor...")
    print("[*] Sistema da biblioteca ativo. Aguardando aproximação do cartão (Ctrl+C para sair)...")
    
    # Prepara o monitoramento do pyscard
    monitor = CardMonitor()
    observador = ObservadorDeCartao()
    monitor.addObserver(observador)

    try:
        # Mantém o script vivo para que o observador continue escutando o hardware
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n[!] Encerrando o sistema a pedido do usuário...")
    finally:
        # Limpa o observador da memória antes de fechar
        monitor.deleteObserver(observador)
        return False # Retorna False para que o main.py lide com o encerramento