# Definição das Classes, Subclasses e Funções 
class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disp = True

    def emprestar(self):
        print(f"O livro '{self.titulo}' foi emprestado com sucesso!")

    def devolver(self):
        print(f"O Livro '{self.titulo}' foi devolvido com sucesso!")

    def descricao(self):
        print("\nDescrição do livro: ")


class Usuario:
    def __init__(self, nome, matricula, livros_emprestados):
        self.nome = nome
        self.matricula = matricula
        self.limite = livros_emprestados
        self.emprestado = 0
        self.livrosE = []

    def pegar_livro(self, livro):
        if self.emprestado < self.limite:
            print(f"\nVocê pegou o livro '{livro}'.")
            self.livrosE.append(livro)
            self.emprestado += 1
        else:
            print("\nVocê atingiu o limite de empréstimos!")


class Professor(Usuario):
    def __init__(self, nome, matricula):
        super().__init__(nome, matricula, 10)


class Aluno(Usuario):
    def __init__(self, nome, matricula):
        super().__init__(nome, matricula, 3)


# Cadastro do usuário (Professor ou Aluno)
print("\n------------  SISTEMA DE BIBLIOTECA  ------------")

nome = input("\nDigite seu nome: ")
matricula = input("\nDigite sua matrícula: ")

classe = int(input("\n1 - Professor\n2 - Aluno\nEscolha seu tipo: "))

if classe == 1:
    usuario = Professor(nome, matricula)
    categoria = "Professor"

elif classe == 2:
    usuario = Aluno(nome, matricula)
    categoria = "Aluno"

else:
    print("\nTipo inválido!")
    classe = int(input("\n1 - Professor\n2 - Aluno\nEscolha novamente: "))

# Livros Disponíveis
while True:
    print("\n----------  LIVROS DISPONÍVEIS  ----------")
    print("\n1- 1984, de George Orwell")
    print("2- Dom Casmurro, de Machado de Assis")
    print("3- O Pequeno Príncipe, de Antoine de Saint-Exupéry")
    print("0- Sair")

    opcao = int(input("\nEscolha um livro: "))

    if opcao == 1:
        print("\nDescrição: Um clássico da ficção científica e distopia que acompanha Winston Smith, um funcionário do Partido em um regime totalitário vigiado pelo onipresente 'Grande Irmão'. A obra explora o controle da informação, a manipulação da linguagem e os limites da liberdade individual.")

        usuario.pegar_livro("1984")

    elif opcao == 2:
        print("\nDescrição: Um dos maiores romances da literatura brasileira, narrado em primeira pessoa por Bento Santiago (o Bentinho). Ele relembra sua infância, o amor por Capitu e o ciúme corrosivo que o leva a duvidar da fidelidade da esposa e do amigo Escobar, deixando em aberto um dos debates mais famosos da literatura.")

        usuario.pegar_livro("Dom Casmurro")

    elif opcao == 3:
        print("\nDescrição: Uma novela poética e filosófica que começa com um piloto de avião fazendo um pouso forçado no deserto do Saara e encontrando um jovem príncipe vindo de outro asteroide. Por meio de encontros simples e simbólicos, o livro reflete sobre amizade, amor, perda e o olhar dos adultos sobre o mundo.")

        usuario.pegar_livro("O Pequeno Príncipe")

    elif opcao == 0:
        print("\nSaindo do sistema...")
        break

    else:
        print("\nOpção inválida!")

# Resumo dos Empréstimos
print("\n----------  RESUMO DOS EMPRÉSTIMOS  ---------")
print(f"\nUsuário: {usuario.nome}")
print(f"Matrícula: {usuario.matricula}")
print(f"Classe: {categoria}")
print(f"Total de livros emprestados: {usuario.emprestado}")

# Livros Emprestados
print("\nLivros emprestados:")

for livro in usuario.livrosE:
    print(f"- Livro: {livro}")
