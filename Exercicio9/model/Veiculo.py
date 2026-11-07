import abc


class Veiculo(abc.ABC):

    def __init__(self, placa, valor):
        self.__placa = placa
        self.__valor = valor
        self.__alugado = False
        self.__historico = []

    def getPlaca(self):
        return self.__placa

    def setPlaca(self, placa):
        self.__placa = placa

    def getValor(self):
        return self.__valor

    def setValor(self, valor):
        self.__valor = valor

    def getAlugado(self):
        return self.__alugado

    @abc.abstractmethod
    def calcularAluguel(self, dias):
        pass

    def alugar(self, cliente, dias):
        if self.__alugado:
            print("Veículo de placa " + self.__placa + " não disponível para aluguel")
            return False
        valor = self.calcularAluguel(dias)
        self.__alugado = True
        self.__historico.append("Veículo placa " + self.__placa + " alugado pelo cliente "
                                + cliente.getNome() + " no valor de R$ " + str(valor))
        print("Aluguel confirmado para o veículo de placa " + self.__placa)
        return True

    def devolver(self):
        if not self.__alugado:
            print("Veículo de placa " + self.__placa + " não estava alugado")
            return False
        self.__alugado = False
        self.__historico.append("Veículo placa " + self.__placa + " devolvido")
        print("Devolução realizada para o veículo de placa " + self.__placa)
        return True

    def listarHistorico(self):
        print("Histórico do veículo de placa " + self.__placa)
        for linha in self.__historico:
            print(linha)
