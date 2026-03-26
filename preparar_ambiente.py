import time

def preparar_ambiente():
    print("\n--------------------------------------------------")
    print("[!] Iniciando sistema de leitura RFID...")
    
    try:
        # Removemos os subprocess.run daqui! 
        # Quem vai garantir que o pcscd está rodando agora é o próprio systemd.
        
        print("[+] Ambiente Linux preparado com sucesso!\n")
        time.sleep(1) # Apenas um pequeno respiro
        return True
        
    except Exception as e:
        print(f"[-] Ocorreu um erro no setup interno: {e}")
        return False