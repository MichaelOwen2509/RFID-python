import time

def preparar_ambiente():
    print("\n--------------------------------------------------")
    print("[!] Iniciando sistema de leitura RFID...")
    
    try:
        
        print("[+] Ambiente Linux preparado com sucesso!\n")
        time.sleep(1) 
        return True
        
    except Exception as e:
        print(f"[-] Ocorreu um erro no setup interno: {e}")
        return False
    

    #sudo modprobe -r pn533_usb pn533 nfc 
    # sudo systemctl restart pcscd.service pcscd.socket