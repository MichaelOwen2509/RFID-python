import nfc

def on_connect(tag):
    print(f"\n[+] Cartão Detectado!")
    print(f"ID do Cartão (UID): {tag.identifier.hex().upper()}")
    return True

try:
    # Apontando diretamente para o ID físico que vimos no lsusb
    with nfc.ContactlessFrontend('usb:072f:2200') as clf:
        print("Aproxime o cartão do leitor ACR122U...")
        clf.connect(rdwr={'on-connect': on_connect})
except Exception as e:
    print(f"Erro ao acessar o leitor: {e}")