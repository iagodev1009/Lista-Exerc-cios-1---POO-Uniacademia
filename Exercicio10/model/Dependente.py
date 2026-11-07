import calendar
from datetime import datetime

DIAS_SEMANA = ("Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
               "Sexta-feira", "Sábado", "Domingo")


class Dependente:
    def __init__(self, nome, dataNascimento):
        self.__nome = nome
        self.__dataNascimento = dataNascimento

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getDataNascimento(self):
        return self.__dataNascimento

    def setDataNascimento(self, dataNascimento):
        self.__dataNascimento = dataNascimento

    def __aniversarioNoAno(self, ano):
        nasc = self.__dataNascimento
        if nasc.month == 2 and nasc.day == 29 and not calendar.isleap(ano):
            return datetime(ano, 2, 28)
        return datetime(ano, nasc.month, nasc.day)

    @staticmethod
    def __semHora(data):
        return datetime(data.year, data.month, data.day)

    def proximoAniversario(self, dataAtual):
        hoje = self.__semHora(dataAtual)
        aniversario = self.__aniversarioNoAno(hoje.year)
        if aniversario < hoje:
            aniversario = self.__aniversarioNoAno(hoje.year + 1)
        return aniversario

    def diasParaAniversario(self, dataAtual):
        hoje = self.__semHora(dataAtual)
        return (self.proximoAniversario(dataAtual) - hoje).days

    def diaSemanaAniversario(self, dataAtual):
        return DIAS_SEMANA[self.proximoAniversario(dataAtual).weekday()]

    def idadeEm(self, referencia):
        nasc = self.__dataNascimento
        return (referencia.year - nasc.year
                - ((referencia.month, referencia.day) < (nasc.month, nasc.day)))
