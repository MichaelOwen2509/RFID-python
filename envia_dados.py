import requests
from smartcard.System import readers
from smartcard.util import toHexString
import time
import subprocess # Biblioteca para rodar comandos no terminal do Linux

# Substitua pela URL gerada no webhook.site
URL_SERVIDOR = "https://webhook.site/SEU-CODIGO-AQUI"

def preparar_ambiente_linux():
    print("--------------------------------------------------")
    print("[!] Preparando o Zorin OS para o leitor RFID...")
    
    try:
        # Comando 1: Expulsar os drivers do Kernel
        print("    -> Removendo drivers conflitantes (digite sua senha se pedir)...")
        subprocess.run(["sudo", "modprobe", "-r", "pn533_usb", "pn533", "nfc"], check=False)
        
        # Comando 2: Reiniciar o gerente de cartões
        print("    -> Reiniciando o serviço pcscd...")
        subprocess.run(["sudo", "systemctl", "restart", "pcscd.service", "pcscd.socket"], check=True)
        
        print("[+] Ambiente Linux preparado com sucesso!\n")
        
        # Dá 2 segundos de pausa para o serviço do Linux respirar e ligar a porta USB
        time.sleep(2) 
        
    except Exception as e:
        print(f"[-] Ocorreu um erro ao preparar o sistema: {e}")

def enviar_para_servidor(uid):
    dados = {
        "id_cartao": uid,
        "leitor": "ACR122U",
        "timestamp": time.time(),
        "projeto": "Sistema de Biblioteca"
    }
    
    try:
        print(f"[>] Enviando pacote HTTP POST para a nuvem...")
        resposta = requests.post(URL_SERVIDOR, json=dados)
        
        if resposta.status_code == 200:
            print("[+] Dados chegaram ao destino com sucesso!")
        else:
            print(f"[-] Erro na API: {resposta.status_code}")
            
    except Exception as e:
        print(f"\n[!] Erro de conexão com a internet: {e}")

def ler_cartao():
    lista_leitores = readers()
    if not lista_leitores:
        print("Nenhum leitor encontrado. Verifique se o cabo USB está conectado.")
        return

    leitor = lista_leitores[0]
    
    try:
        conexao = leitor.createConnection()
        conexao.connect()
        comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
        resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

        if sw1 == 144 and sw2 == 0:
            uid_hex = toHexString(resposta).replace(" ", "")
            print(f"[+] Cartão lido! UID: {uid_hex}")
            
            enviar_para_servidor(uid_hex)
            
    except Exception as e:
        print(f"Erro na leitura: {e}")

if __name__ == '__main__':
    # A ordem exata: primeiro arruma o Linux, depois lê o cartão!
    preparar_ambiente_linux()
    ler_cartao()