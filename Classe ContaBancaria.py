class ContaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = 0.0
        self.set_saldo(saldo)
        
    def get_titular(self):
        return self.__titular
    
    def set_saldo(self, saldo):
        if saldo >= 0:
            self.__saldo = saldo
        else:
            print("Valor do saldo não permitido")

    def get_saldo(self):
        return self.__saldo
         
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Recebemos seu depósito de R${valor:.2f}")
        else:
            print("Depósito não aceito. Valor inválido.")

class ContaCorrente(ContaBancaria):
    def __init__(self, titular, saldo, limite=1500.0):
        self.__limite = limite
        super().__init__(titular, saldo)

    def limite(self):
        return self.get_saldo

    def set_novo_saldo(self, saldo):
        if saldo >= - self.__limite:
            self._ContaBancaria__saldo = saldo
        else:
            print("Valor do saldo não permitido")

    def sacar(self, valor):
        if valor > 0 and self.get_saldo() + self.__limite >= valor:
            novo_saldo = self.get_saldo() - valor
            self.set_novo_saldo(novo_saldo)
            print(f"Saque de R${valor:.2f} realizado!")
        else:
            print("Saque não permitido. Saldo e limite insuficientes.")

    def extrato(self):
        print("\n--------  EXTRATO CONTA CORRENTE  -------")
        print(f"Titular: {self.get_titular()}")
        print(f"Saldo: R${self.get_saldo():.2f}")
        print(f"Limite disponível: R${self.__limite + self.get_saldo():.2f}")
        print("\n-----------------------------------------\n")

conta = ContaCorrente("Ana Souza", 1000.00)

conta.extrato()

conta.sacar(2000.00)

conta.extrato()

conta.depositar(500.00)

conta.extrato()

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.set_taxa_rendimento(taxa_rendimento)

    def set_taxa_rendimento(self, taxa):
        if 0.1 <= taxa <= 5.0:
            self.__taxa_rendimento = taxa
        else:
            print("Taxa inválida! Informe um valor entre 0.1% e 5.0%.")
            self.__taxa_rendimento = 0.1

    def get_taxa_rendimento(self):
        return self.__taxa_rendimento

    def render(self):
        rendimento = self.get_saldo() * (self.__taxa_rendimento / 100)
        self.set_saldo(self.get_saldo() + rendimento)
        print(f"Rendimento de R${rendimento:.2f} aplicado!")

    def extrato(self):
        print("\n--------  EXTRATO CONTA POUPANÇA  --------")
        print(f"Titular: {self.get_titular()}")
        print(f"Saldo: R${self.get_saldo():.2f}")
        print(f"Taxa de rendimento: {self.__taxa_rendimento:.2f}%")
        print("\n-----------------------------------------\n")

poupanca = ContaPoupanca("Maria Gonçalves", 1000.00, 2.5)

poupanca.extrato()

poupanca.render()

poupanca.extrato()

