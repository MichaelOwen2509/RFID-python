import time
import subprocess

NOTEBOOK = True 

def executar_comando_linux(comando):
    try:
        print(f"[*] Executando no terminal: {comando}")
        subprocess.run(comando, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except subprocess.CalledProcessError as e:
        print(f"[-] Erro ao tentar rodar o comando: {comando}")
        print(f"[-] Detalhes: {e.stderr.decode('utf-8').strip()}")
        return False

def preparar_ambiente():
    print("\n--------------------------------------------------")
    print("[!] Iniciando sistema de leitura RFID...")
    
    if NOTEBOOK:
        print("[!] Modo Desktop ativado. Liberando o leitor NFC do sistema...")

        sucesso_mod = executar_comando_linux("sudo modprobe -r pn533_usb pn533 nfc")
        sucesso_sys = executar_comando_linux("sudo systemctl restart pcscd.service pcscd.socket")
        
        if not sucesso_mod or not sucesso_sys:
            print("[-] Falha ao preparar os drivers.")
            return False
    else:
        print("[*] Modo Raspberry Pi ativado. Pulando liberação de drivers.")

    print("[+] Ambiente preparado com sucesso!\n")
    time.sleep(1)
    return True