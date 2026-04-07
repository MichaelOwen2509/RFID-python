import time

import preparar_ambiente
import ler_cartoes


if __name__ == '__main__':
    while True:
        sucesso_preparo = preparar_ambiente.preparar_ambiente()
        
        if sucesso_preparo:
            ler_cartoes.ler_cartoes()
            
        print("\n[!] O sistema entrará em modo de recuperação em 5 segundos...")
        time.sleep(5)