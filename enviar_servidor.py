import requests
import time

URL_SERVIDOR = "http://192.168.81.178:5000/receber_leitura"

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