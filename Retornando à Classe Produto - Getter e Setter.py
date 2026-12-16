class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = nome
        self.__preco = 0
        self.__estoque = 0
        self.set_preco(preco)
        self.set_estoque(estoque)

    def set_estoque(self,estoque):
        if estoque >= 0:
            self.__estoque = estoque
        else:
            print("O estoque do produto não pode ser negativo. Operação não realizada.")

    def set_vender(self, qtd):
        if qtd >= 0:
            if qtd <= self.__estoque:
                self.__estoque -= qtd  
                print(f"Vendido: {qtd} unidades de {self.__nome}  |  Preço unitário: R$({self.__preco:.2f})  -  Total: R$({qtd * self.__preco:.2f})" )
            else:
                print("Quantidade excedida! Entre em contato conosco para fazer uma encomenda ou tirar dúvidas.")

    def set_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("O preço do produto não pode ser negativo. Operação não realizada.")

    def get_produto(self):
        return self.__estoque

produto = Produto("Caderno", -3.0, 100)

print(f"Quantidade de produtos inicial: {produto.get_produto()}")

produto.set_vender(45)

print(f"Quantidade de produtos restantes no estoque: {produto.get_produto()}")
