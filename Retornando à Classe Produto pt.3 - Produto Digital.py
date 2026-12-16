class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir(self):
        print(f"Produto: {self.nome} | Preço: R$ {self.preco:.2f}")

class ProdutoDigital(Produto):
    def __init__(self, nome, preco, formato, tamanho_mb):
        super().__init__(nome, preco)
        self.set_formato(formato)
        self.set_tamanho_mb(tamanho_mb)

    def get_formato(self):
        return self.__formato

    def set_formato(self, formato):
        if isinstance(formato, str) and formato.strip() != "":
            self.__formato = formato
        else:
            print("Erro: O formato deve ser um texto não vazio!")
            self.__formato = "Indefinido"

    def get_tamanho_mb(self):
        return self.__tamanho_mb

    def set_tamanho_mb(self, tamanho_mb):
        if tamanho_mb > 0:
            self.__tamanho_mb = tamanho_mb
        else:
            print("Erro: O tamanho em MB deve ser maior que 0!")
            self.__tamanho_mb = 1.0

    def exibir(self):
        print(f"Produto Digital: {self.nome} | Preço: R$ {self.preco:.2f} | Formato: {self.__formato} | Tamanho: {self.__tamanho_mb} MB")

ebook = ProdutoDigital("Aprenda Python", 49.90, "PDF", 15.5)
ebook.exibir()  