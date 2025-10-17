from service.pessoa_service import PessoaService
class PessoaController:
    def __init__(self):
        self.pessoa_service = PessoaService()

    def cria_pessoa(self, nome, idade):
        return self.pessoa_service.cria_pessoa(nome, idade)