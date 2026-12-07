class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = ""
        self.__preco = 0.0
        self.__estoque = 0
        self.valido = True
        self.set_nome(nome)
        self.set_preco(preco)
        self.set_estoque(estoque)
        

    def set_estoque(self,estoque):
        if estoque >= 0:
            self.__estoque = estoque
        else:
            print("O estoque do produto não pode ser negativo. Operação não realizada.")
            self.valido = False

    def vender(self, qtd):
        if qtd >= 0:
            if qtd <= self.__estoque:
                self.__estoque -= qtd  
                print("\nProduto não perecível:")
                print(f"\nVendido: {qtd} unidades de {self.__nome}  |  Preço unitário: R$({self.__preco:.2f})  -  Total: R$({qtd * self.__preco:.2f})" )
                print(f"\nQuantidade de produtos restantes no estoque: {produto.get_produto()}\n")
            else:
                print("Quantidade excedida! Entre em contato conosco para fazer uma encomenda ou tirar dúvidas.")

    def set_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("O preço do produto não pode ser negativo. Operação não realizada.")
            self.valido = False

    def set_nome(self, nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome do produto deve ter pelo menos 2 caracteres e não passar de 100. Operação não realizada.")
            self.valido = False

    def get_produto(self):
        if len(self.__nome) > 2:
            return self.__estoque
        else:
            print("Produto não cadastrado por erro.")

produto = Produto("Caderno", 15.40, 100)

if produto.valido == True:
    print(f"Quantidade de produtos inicial: {produto.get_produto()}")

produto.vender(45)

class ProdutoEletronico(Produto):
    def __init__(self, nome, preco, estoque, garantia_meses):
        super().__init__(nome, preco, estoque)
        self.__garantia_meses = 0
        self.set_garantia_meses(garantia_meses)

    def set_garantia_meses(self, garantia_meses):
        if garantia_meses >= 0:
            self.__garantia_meses = garantia_meses
        else:
            print("Produtos eletrônicos não podem ter garantia negativa. Operação não realizada.")
            self.valido = False

    def exibir_garantia(self):
            print("\nProduto Eletrônico:")
            print(f"\nNome: {self._Produto__nome}  |  Estoque: {self._Produto__estoque}  | Preço unitário: R$({self._Produto__preco:.2f})  -  Valor Total / Est: R$({self._Produto__estoque * self._Produto__preco:.2f})" )

            if self.__garantia_meses > 0:
                print(f"\nEsse produto possui garantia de {self.__garantia_meses} meses.\n")
            else: 
                print("\nEsse produto não possui garantia.\n")   

tv = ProdutoEletronico("TV", 2200, 50, 36)

ProdutoEletronico.exibir_garantia(tv)
