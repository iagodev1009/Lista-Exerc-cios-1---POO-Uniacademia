import calendar
from datetime import datetime

ADICIONAL_DEPENDENTE = 100.0
IDADE_LIMITE = 18


# Obrigatório x opcional em cada associação:
#   Funcionario - Cargo (1):          OBRIGATÓRIA. Todo funcionário tem um cargo
#                                      (é o cargo que dá o salário bruto), vai no construtor.
#   Funcionario - Ocorrencia (0..*):  OPCIONAL. Pode ter zero ocorrências (lista começa vazia).
#   Funcionario - Dependente (0..*):  OPCIONAL. Pode ter zero dependentes (lista começa vazia).
class Funcionario:
    def __init__(self, nome, cargo):
        self.__nome = nome
        self.__cargo = cargo
        self.__ocorrencias = []
        self.__dependentes = []

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getCargo(self):
        return self.__cargo

    def setCargo(self, cargo):
        self.__cargo = cargo

    def addOcorrencias(self, ocorrencia):
        self.__ocorrencias.append(ocorrencia)

    def removeOcorrencias(self, ocorrencia):
        self.__ocorrencias.remove(ocorrencia)

    def addDependentes(self, dependente):
        self.__dependentes.append(dependente)

    def removeDependentes(self, dependente):
        self.__dependentes.remove(dependente)

    def calcularSalarioLiquido(self, mes, ano):
        salario = self.getCargo().getSalarioBruto()

        for o in self.__ocorrencias:
            data = o.getData()
            if data.month == mes and data.year == ano:
                salario += o.getAcrescimo()
                salario -= o.getDesconto()

        ultimoDia = calendar.monthrange(ano, mes)[1]
        referencia = datetime(ano, mes, ultimoDia)
        for d in self.__dependentes:
            if d.idadeEm(referencia) < IDADE_LIMITE:
                salario += ADICIONAL_DEPENDENTE

        return salario
