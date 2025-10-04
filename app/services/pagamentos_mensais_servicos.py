import requests 
from app.models.pagamentos_mensais import PagamentosMensais

#Sevice  para lidar com coleta da api e pre-processamento

class PagamentosMensaisServicos:
    
    def __init__(self, url_api, pre_processador):
        self.url_api = url_api
        self.pre_processador = pre_processador
        
    def obter_e_processar(self):
        reposta = resquests.get(self.url_api)
        resposta = requests.get(self.url_api)
        dados = resposta.json()
        dados_brutos = dados.get("value", [])
        
        #pre processa cada item da reposta
        processados = [self.pre_processador.processar(item) for item in dados_brutos]
        return processados


