## Objetivo: 1 - Criar Candles
#  pegar dados assincrono do arquivo csv
#  A cada 60 registros no csv ele vai formar um candle

import pandas as pd
import os

if os.path.exists("candles.csv"):
    os.remove("candles.csv")



def create_candle(data):
    candle = None
    semaforo = True

    for index, row in data.iterrows():

        price = row["price"]
        time_sec = int(row["time"].split(":")[2])

        if time_sec == 0:
            candle = {
                "abertura": price,
                "fechamento": 0.0,
                "preco_min": price,
                "preco_max": price,
                "type": "cinza"
            }    

        if candle is None:
            continue
        

        candle["preco_min"] = min(candle["preco_min"], price)
        candle["preco_max"] = max(candle["preco_max"], price)

        if time_sec == 59:
            candle["fechamento"] = price

            ## venda ou compra
            if candle["fechamento"] > candle["abertura"]:
                candle["type"] = "buy"
            elif candle["fechamento"] < candle["abertura"]:
                candle["type"] = "sell"
            else:
                candle["type"] = "undefined"


            ## Registro no arquivo .csv
            df = pd.DataFrame([candle])
            if not os.path.exists("candles.csv"):
                df.to_csv("candles.csv", index=False)
            else:
                df.to_csv("candles.csv", index=False, mode="a", header=False)

            candle = None


data = pd.read_csv("app/data/websocket_data.csv")
create_candle(data)
        

#############

    

    

    
        

