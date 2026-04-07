import requests
import time

URL_SERVIDOR = "http://192.168.81.178:5000/receber_leitura"

def enviar_servidor(uid):
    dados = {
        "id_cartao": uid,
        "timestamp": time.time()
    }
    
    try:
        print(f"[>] Enviando pacote HTTP POST para a API...")
        
        resposta = requests.post(URL_SERVIDOR, json=dados, timeout=5)
        
        if resposta.status_code == 200:
            print("[+] Dados chegaram ao servidor com sucesso!")
        else:
            print(f"[-] Erro no servidor. Código: {resposta.status_code}")
            
    except requests.exceptions.Timeout:
        print("\n[!] Erro: O servidor demorou muito para responder (Timeout).")
    except Exception as e:
        print(f"\n[!] Erro de conexão com a internet ou servidor fora do ar: {e}")