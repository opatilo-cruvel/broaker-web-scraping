## Objetivo: 1 - Criar Candles
#  pegar dados assincrono do arquivo csv
#  A cada 60 registros no csv ele vai formar um candle

def create_candle(registro):

    candle = {
        "abertura": registro.preco,
        "fechamento": 0.0,
        "preco_min": registro.preco,
        "preco_max": registro.preco,
        "color": "cinza"
    }



    while registro.time.segundo != 60:
        while (registro.time.segundos <= 59):

            if registro.time.segundos == 00:
                candle["abertura"] = registro.preco

            if registro.time.segundos <= 59:
                if (candle["preco_min"] > registro.preco):
                    candle["preco_min"] = registro.preco

                elif (candle["preco_max"] < registro.preco):
                    candle["preco_max"] = registro.preco

            if registro.time.segundos == 59:
                candle["fechamento"] = registro.preco

                # quebrando o loop a força:
                registro.time.segundos = 60


        break


    return candle



    

    

    

    
        

