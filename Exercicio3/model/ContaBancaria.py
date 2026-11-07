class ContaBancaria:

    def __init__(self, titular, saldo=0.0):
        self.__titular = titular
        self.__saldo = saldo
        self.__historico = []

    def getTitular(self):
        return self.__titular

    def setTitular(self, titular):
        self.__titular = titular

    def getSaldo(self):
        return self.__saldo

    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido")
            return False
        self.__saldo = self.__saldo + valor
        self.__historico.append("Depósito de R$ " + str(valor))
        return True

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido")
            return False
        if valor > self.__saldo:
            print("Saldo insuficiente")
            return False
        self.__saldo = self.__saldo - valor
        self.__historico.append("Saque de R$ " + str(valor))
        return True

    def transferir(self, destino, valor):
        if self.sacar(valor):
            return destino.depositar(valor)
        return False

    def exibirExtrato(self):
        print("Extrato de " + self.__titular)
        for linha in self.__historico:
            print(linha)
        print("Saldo atual: R$ " + str(self.__saldo))
