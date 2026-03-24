import requests
import time

URL_SERVIDOR = "https://webhook.site/53e7c4d8-6987-4da3-9a1b-0e09d0115fdb"

def enviar_servidor(uid):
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