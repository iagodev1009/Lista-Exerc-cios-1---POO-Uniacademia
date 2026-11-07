class Pessoa:
    def __init__(self, sexo, peso, altura):
        self.__sexo = sexo
        self.__peso = peso
        self.__altura = altura

    def getSexo(self):
        return self.__sexo

    def setSexo(self, sexo):
        self.__sexo = sexo

    def getPeso(self):
        return self.__peso

    def setPeso(self, peso):
        self.__peso = peso

    def getAltura(self):
        return self.__altura

    def setAltura(self, altura):
        self.__altura = altura

    def calcularImc(self):
        imc = self.__peso / (self.__altura ** 2)

        if self.__sexo == "F":
            l1, l2, l3, l4 = 19.1, 25.8, 27.3, 32.3
        elif self.__sexo == "M":
            l1, l2, l3, l4 = 20.7, 26.4, 27.8, 31.1
        else:
            raise ValueError("Sexo deve ser 'F' ou 'M'")

        if imc < l1:
            return "abaixo do peso"
        if imc < l2:
            return "no peso normal"
        if imc < l3:
            return "marginalmente acima do peso"
        if imc < l4:
            return "acima do peso ideal"
        return "obeso"
