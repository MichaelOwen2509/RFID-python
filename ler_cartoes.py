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

    # Loop Interno: Fica rodando infinitamente enquanto o leitor estiver conectado
    while True:
        try:
            conexao = leitor.createConnection()
            conexao.connect()
            comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
            resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

            if sw1 == 144 and sw2 == 0:
                uid_hex = toHexString(resposta).replace(" ", "")
                
                # Só dispara para a rede se for uma leitura nova
                if uid_hex != ultimo_uid:
                    print(f"\n[+] Cartão detectado! UID: {uid_hex}")
                    enviar_servidor(uid_hex)
                    ultimo_uid = uid_hex
                    print("\n[*] Aguardando próximo cartão...")
                    
        except Exception as e:
            # Se cair aqui, significa que não tem cartão em cima do leitor neste exato momento.
            # Limpamos a memória para permitir que o mesmo usuário passe o cartão novamente, se quiser.
            ultimo_uid = None
            
            # Se o erro for grave (alguém arrancou o cabo do leitor no meio da operação)
            erro_str = str(e).lower()
            if "removed" in erro_str or "reader" in erro_str:
                print("\n[!] ALERTA: Leitor USB desconectado subitamente!")
                return False # Quebra o loop interno e pede ajuda para o loop externo

        # O respiro do processador (muito importante em sistemas IoT)
        time.sleep(0.5)