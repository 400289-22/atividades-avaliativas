class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


    def exibir(self):
        print(f"Produto: {self.nome} | Preço: R$ {self.preco:.2f}")




class ProdutoAlimenticio(Produto):
    def __init__(self, nome, preco, calorias_por_porcao):
        super().__init__(nome, preco)
        self.calorias_por_porcao = calorias_por_porcao


    def exibir(self):
        super().exibir()
        print(f"Calorias por porção: {self.calorias_por_porcao} kcal")




class ProdutoOrganico(ProdutoAlimenticio):
    def __init__(self, nome, preco, calorias_por_porcao, certificadora):
        super().__init__(nome, preco, calorias_por_porcao)
        self.certificadora = certificadora


    def exibir(self):
        super().exibir()
        print(f"Certificadora: {self.certificadora}")


maca = ProdutoOrganico("Maçã Fuji Orgânica", 12.50, 52, "IBD Certificações")
maca.exibir()