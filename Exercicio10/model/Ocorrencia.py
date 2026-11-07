class Ocorrencia:
    def __init__(self, data, descricao, acrescimo=0.0, desconto=0.0):
        self.__data = data
        self.__descricao = descricao
        self.__acrescimo = acrescimo
        self.__desconto = desconto

    def getData(self):
        return self.__data

    def setData(self, data):
        self.__data = data

    def getDescricao(self):
        return self.__descricao

    def setDescricao(self, descricao):
        self.__descricao = descricao

    def getAcrescimo(self):
        return self.__acrescimo

    def setAcrescimo(self, acrescimo):
        self.__acrescimo = acrescimo

    def getDesconto(self):
        return self.__desconto

    def setDesconto(self, desconto):
        self.__desconto = desconto
