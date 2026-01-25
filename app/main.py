"""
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
"""

from dotenv import load_dotenv
import os
import threading
import pandas as pd
import time

from app.login import Login
from app.websocket_listener import websocket_loop, wait_for_exit


def main():
    # 🔹 Carrega variáveis de ambiente
    load_dotenv()

    email = os.getenv("EMAIL")
    password = os.getenv("PASSWORD")

    if not email or not password:
        raise Exception("❌ EMAIL ou PASSWORD não definidos no .env")

    # 🔹 Login / Selenium
    login = Login(email, password)
    driver = login.logar()

    # 🔹 Garante que o CSV existe antes de ler
    csv_path = os.path.join(
        os.path.dirname(__file__),
        "data",
        "websocket_data.csv"
    )

    if os.path.exists(csv_path):
        data = pd.read_csv(csv_path)
        print(f"📊 CSV carregado com {len(data)} registros")
    else:
        print("📄 CSV ainda não existe, será criado pelo listener")

    # 🔹 Threads
    t_ws = threading.Thread(
        target=websocket_loop,
        args=(driver,),
        daemon=True
    )

    t_exit = threading.Thread(
        target=wait_for_exit,
        daemon=True
    )

    t_ws.start()
    t_exit.start()

    # 🔹 Loop principal (mantém o programa vivo)
    try:
        while t_ws.is_alive():
            time.sleep(1)
    except KeyboardInterrupt:
        print("🛑 Interrupção manual detectada")

    # 🔹 Encerramento limpo
    print("🧹 Encerrando navegador...")
    driver.quit()
    print("✅ Programa finalizado")


if __name__ == "__main__":
    main()
