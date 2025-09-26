from pymongo import MongoClient

class PagamentosMensaisRepositorio:
    def __init__(self, mongo_uri, mongo_db):
        self.cliente = mongoClient(mongo_uri)
        self.colecao = self.cliente[mongo_db]["pagamentos_mensais"]
        
    def inserir(self, pagamentos_mensais):
        #insere um documento meda na colecao
        self.colecao.insert_one(pagamentos_mensais.to_dict())
        