'''
O main.py deve:

✔️ Criar objetos
✔️ Orquestrar o fluxo
✔️ Chamar métodos de alto nível
✔️ Ler configurações
✔️ Iniciar a aplicação

O main.py NÃO deve:

❌ Conter regras de negócio
❌ Ter classes grandes
❌ Falar direto com Selenium, DB, API
❌ Ter código reutilizável

'''


from dotenv import load_dotenv
import os
import threading

from app import Login
from app import websocket_loop, wait_for_exit



def main():

    load_dotenv()

    login = Login(os.getenv("USER"), os.getenv("PASSWORD"))
    driver = login.logar()    

    t1 = threading.Thread(target=websocket_loop, args=(driver,))
    t2 = threading.Thread(target=wait_for_exit)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Fechando navegador...")
    driver.quit
    print("Programa finalizado")




if __name__ == "__main__":
    main()
