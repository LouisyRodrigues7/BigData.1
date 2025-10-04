class Configuracao:
    # URI de conexão com MongoDB Atlas
    MONGO_URI = "mongodb+srv://louisymarcelle_db_user:xPVmpWj4nHF@cluster0.pnshjdq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    
    # Nome do banco dentro do Cluster
    MONGO_DB = "Cluster0"  

    # URL da API do Banco Central
    BCB_API_URL = (
        "https://olinda.bcb.gov.br/olinda/servico/MPV_DadosAbertos/versao/v1/odata/"
        "MeiosdePagamentosMensalDA(AnoMes=@AnoMes)?@AnoMes='2023%2C2024%2C2025'&"
        "$top=100&$format=json&"
        "$select=AnoMes,quantidadePix,valorPix,quantidadeTED,quantidadeBoleto,valorBoleto"
    )
