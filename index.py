from app.confi import Configuracao
from app.repositories.pagamentos_mensais_repositorio import PagamentosMensaisRepositorio
from app.services.pagamentos_mensais_servicos import PagamentosMensaisServicos
from app.preprocessors.pagamentos_mensais_preprocessador import PagamentosMensaisProcessador
from app.utils.seguranca import uri_valida

def main():
    #Validacao da uri do banco 
    if not uri_valida(Configuracao.MONGO_URI):
        raise ValueError("MONGO_URI inválida!")
    
    repositorio = PagamentosMensaisRepositorio(Configuracao.MONGO_URI, Configuracao.MONGO_DB)
    pre_processador = PagamentosMensaisProcessador()
    servico  = PagamentosMensaisServicos(Configuracao.BCB_API_URL, pre_processador)
    pagamentos_mensais = servico.obter_e_processar()
    for registro in pagamentos_mensais:
        repositorio.inserir(registro)
    print("Dados inseridos com sucesso!")
    
if __name__ == "main":
    main()