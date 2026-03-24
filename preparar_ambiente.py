import subprocess
import time

def preparar_ambiente():
    print("\n--------------------------------------------------")
    print("[!] Preparando o OS para o leitor RFID...")
    
    try:
        subprocess.run(["sudo", "modprobe", "-r", "pn533_usb", "pn533", "nfc"], check=False)
        subprocess.run(["sudo", "systemctl", "restart", "pcscd.service", "pcscd.socket"], check=True)
        
        print("[+] Ambiente Linux preparado com sucesso!\n")
        time.sleep(2)
        return True
        
    except Exception as e:
        print(f"[-] Ocorreu um erro ao preparar o sistema: {e}")
        return False