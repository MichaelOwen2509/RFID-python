from smartcard.System import readers
from smartcard.util import toHexString

def ler_cartao():
    # Pega a lista de leitores conectados ao pcscd
    lista_leitores = readers()
    
    if not lista_leitores:
        print("Nenhum leitor encontrado. Conecte o dispositivo ACR122U.")
        return

    leitor = lista_leitores[0]
    print(f"Usando o leitor: {leitor}")

    try:
        # Tenta conectar ao cartão que está no leitor
        conexao = leitor.createConnection()
        conexao.connect()

        # Comando para pedir o UID do cartão
        comando_obter_uid = [0xFF, 0xCA, 0x00, 0x00, 0x00]
        
        # Envia o comando e recebe a resposta do cartão
        resposta, sw1, sw2 = conexao.transmit(comando_obter_uid)

        # Os códigos 144 e 0 significam "Sucesso" na leitura
        if sw1 == 144 and sw2 == 0:
            uid_hex = toHexString(resposta).replace(" ", "")
            print(f"\n[+] Sucesso! ID do Cartão (UID): {uid_hex}")
        else:
            print("Cartão detectado, mas não foi possível extrair o UID.")
            
    except Exception as e:
        print(f"Erro na leitura. Certifique-se de deixar o cartão sobre o leitor. Detalhe: {e}")

if __name__ == '__main__':
    ler_cartao()



#sudo modprobe -r pn533_usb pn533 nfc
#sudo systemctl restart pcscd.service pcscd.socket
#python3 teste_smartcard.py