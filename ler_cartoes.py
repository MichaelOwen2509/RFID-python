from smartcard.System import readers
from smartcard.util import toHexString
import time

from enviar_servidor import enviar_servidor

def ler_cartoes():
    lista_leitores = readers()
    if not lista_leitores:
        print("[-] Nenhum leitor encontrado. Verifique se o cabo USB está conectado.")
        return False # Retorna False para avisar o sistema que deu problema físico

    leitor = lista_leitores[0]
    print(f"[+] Usando o leitor: {leitor}")
    print("[*] Sistema da biblioteca ativo. Aguardando aproximação do cartão (Ctrl+C para sair)...")

    ultimo_uid = None
    ultimo_tempo_envio = 0  # Guarda a hora exata do último envio para a API
    cooldown_segundos = 3   # Tempo mínimo de espera entre requisições (evita o Erro 429)

    # Loop Interno: Fica rodando infinitamente enquanto o leitor estiver conectado
    while True:
        try:
            conexao = leitor.createConnection()
            conexao.connect()
            comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
            resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

            if sw1 == 144 and sw2 == 0:
                uid_hex = toHexString(resposta).replace(" ", "")
                tempo_atual = time.time() # Pega os segundos exatos deste momento
                
                # A catraca lógica: Só avança se já passou o tempo de cooldown
                if (tempo_atual - ultimo_tempo_envio) >= cooldown_segundos:
                    
                    # Só dispara para a rede se for uma leitura nova ou se o cartão foi retirado e colocado de novo
                    if uid_hex != ultimo_uid:
                        print(f"\n[+] Cartão detectado! UID: {uid_hex}")
                        
                        # Envia para a nuvem
                        enviar_servidor(uid_hex)
                        
                        # Atualiza as memórias do sistema
                        ultimo_uid = uid_hex
                        ultimo_tempo_envio = tempo_atual
                        
                        print("\n[*] Aguardando próximo cartão...")
                    
        except Exception as e:
            # Se cair aqui, significa que não tem cartão em cima do leitor neste exato momento.
            # Limpamos a memória do último cartão para permitir nova leitura.
            ultimo_uid = None
            
            # Se o erro for grave (alguém arrancou o cabo do leitor no meio da operação)
            erro_str = str(e).lower()
            if "removed" in erro_str or "reader" in erro_str:
                print("\n[!] ALERTA: Leitor USB desconectado subitamente!")
                return False # Quebra o loop interno e pede ajuda para o loop externo

        # O respiro do processador (muito importante em sistemas IoT)
        time.sleep(0.5)