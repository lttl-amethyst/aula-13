
class Livro:

    def __init__(self, titulo, autor, exemplares_disponiveis):

        self.titulo = titulo
        self.autor = autor 
        self._exemplares_disponiveis = exemplares_disponiveis

    @property
    def exemplares_disponiveis(self):
        return self._exemplares_disponiveis

    @exemplares_disponiveis.setter  
    def exemplares_disponiveis(self, valor):
        if valor < 0:
            print(f"Não é possível definir exemplares negativos para {self.titulo}!")
        else:
            self._exemplares_disponiveis = valor


    def informacoes(self):
        print(f"Livro: {self.titulo} | Autor: {self.autor} | Exemplares disponíveis: {self.exemplares_disponiveis}")

    def vender_exemplar(self, qtd):
        if qtd > self.exemplares_disponiveis:
            print(f"Não há exemplares suficientes para {self.titulo}! Restam apenas: {self.exemplares_disponiveis}.")
        else:
            self.exemplares_disponiveis -= qtd 
        print(f"{qtd} exemplar(es) emprestado(s) para {self.titulo}. Exemplares restantes: {self.exemplares_disponiveis}")
    def repor_exemplar(self, qtd):
        self.exemplares_disponiveis += qtd 
        print(f" {qtd} exemplar(es) foram devolvidos para {self.titulo}. Agora há: {self.exemplares_disponiveis}.")
    

livro1 = Livro("Crime e Castigo", "Fiódor Dostoiévski", 100)
livro2 = Livro("O Colecionador", "John Fowles", 50)


livro1.informacoes()
livro2.informacoes()


livro1.vender_exemplar(30)
livro2.vender_exemplar(60) 


livro2.repor_exemplar(20)


livro1.exemplares_disponiveis = -10 


livro1.informacoes()
livro2.informacoes() 