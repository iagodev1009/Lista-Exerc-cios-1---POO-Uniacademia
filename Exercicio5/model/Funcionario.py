class Funcionario:

    def __init__(self, nome):
        self.__nome = nome
        self.__dependentes = []

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def addDependentes(self, dependente):
        self.__dependentes.append(dependente)

    def removeDependentes(self, dependente):
        self.__dependentes.remove(dependente)

    def listarDependentes(self, dataAtual):
        print("Dependentes de " + self.__nome)
        for dep in self.__dependentes:
            nascimento = dep.getDataNascimento().strftime("%d/%m/%Y")
            proximo = dep.proximoAniversario(dataAtual).strftime("%d/%m/%Y")
            faltam = dep.diasParaAniversario(dataAtual)
            diaSemana = dep.diaSemanaAniversario(dataAtual)
            print(dep.getNome() + " | nascimento: " + nascimento + " | próximo aniversário: "
                  + proximo + " | faltam " + str(faltam) + " dias | " + diaSemana)
