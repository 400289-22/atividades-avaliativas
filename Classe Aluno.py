class Aluno:
    def __init__(self, nome, idade, peso_kg, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso_kg = 0.0
        self.__mensalidade = 0.0
        self.valido = True
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso_kg(peso_kg)
        self.set_mensalidade(mensalidade) 

    def get_nome(self):
        return self.__nome 

    def set_nome(self, nome):
        if len(nome) >= 3 and len(nome) < 80:
            self.__nome = nome
        else:
            print("\nAluno com nome inválido. Operação não realizada!")
            self.valido = False

    def get_idade(self):
        return self.__idade

    def set_idade(self, idade):
        if idade >= 14 and idade <= 80:
            self.__idade = idade
        else:
            print("Sua idade excede, ou não chega na idade limite. Operação não realizada!")
            self.valido = False

    def get_peso_kg(self):
        return self.__peso_kg

    def set_peso_kg(self, peso_kg):
        if peso_kg > 0:
            self.__peso_kg = peso_kg
        else:
            print("Peso inválido. Operação não realizada!")
            self.valido = False

    def get_mensalidade(self):
        return self.__mensalidade 

    def set_mensalidade(self, mensalidade):
        if mensalidade > 0:
            self.__mensalidade = mensalidade
            print(f"\nSua mensalidade é de R${self.__mensalidade:.2f}")
        else:
            print("\nErro! A mensalidade não deve ter valor negativo, nem ser igual a 0.")
            self.valido = True
        
    def exibir(self):
        print("\n----------  FICHA DO ALUNO  ---------\n")
        print(f"Nome: {self.__nome}  |  Idade: {self.__idade}  |  Peso(Kg): {self.__peso_kg}  |  Mensalidade: R${self.__mensalidade:.2f}\n")

aluno = Aluno("Ana", 19, 73.5, 100.00)

aluno.exibir()

