class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.__titular = titular
        self.__saldo = 0.0
        self.set_saldo(saldo_inicial)  # Já usa o setter

# -------  GETTER  -------
    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

# ---  SETTER COM VALIDAÇÃO  ---
    def set_saldo(self, valor):
        if valor >= 0:
            self.__saldo = valor 
        else:
            print("Saldo inicial não pode ser negativo. Operação não realizada.")

# Testando
conta = ContaBancaria("Ana", 10000.0)
conta.set_saldo(-550.0)          # Saldo não pode ser negativo.
print(conta.get_saldo())         # 10000.0 - valor original preservado.
