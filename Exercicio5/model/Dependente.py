import calendar
from datetime import datetime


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
        mes = self.__dataNascimento.month
        dia = self.__dataNascimento.day
        if mes == 2 and dia == 29 and not calendar.isleap(ano):
            dia = 28
        return datetime(ano, mes, dia)

    def proximoAniversario(self, dataAtual):
        aniversario = self.__aniversarioNoAno(dataAtual.year)
        if aniversario.date() < dataAtual.date():
            aniversario = self.__aniversarioNoAno(dataAtual.year + 1)
        return aniversario

    def diasParaAniversario(self, dataAtual):
        aniversario = self.proximoAniversario(dataAtual)
        diferenca = aniversario.date() - dataAtual.date()
        return diferenca.days

    def diaSemanaAniversario(self, dataAtual):
        semana = ("Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
                  "Sexta-feira", "Sábado", "Domingo")
        aniversario = self.proximoAniversario(dataAtual)
        return semana[aniversario.weekday()]
