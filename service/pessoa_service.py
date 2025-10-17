from model.pessoa import Pessoa
class PessoaService:
    def cria_pessoa(self, nome, idade):
        pessoa = Pessoa(nome, idade)
        return pessoa