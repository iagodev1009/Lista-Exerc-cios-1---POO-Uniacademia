import unittest

from model.Pessoa import Pessoa

ABAIXO = "abaixo do peso"
NORMAL = "no peso normal"
MARGINAL = "marginalmente acima do peso"
ACIMA = "acima do peso ideal"
OBESO = "obeso"


def imcDe(sexo, imc):
    return Pessoa(sexo, imc, 1.0).calcularImc()


class TesteImc(unittest.TestCase):

    def testeExemplosDaLista(self):
        self.assertEqual(Pessoa("F", 60.0, 1.65).calcularImc(), NORMAL)
        self.assertEqual(Pessoa("M", 100.0, 1.80).calcularImc(), ACIMA)

    def testeMulheres(self):
        casos = [
            (19.0, ABAIXO), (19.1, NORMAL), (25.7, NORMAL),
            (25.8, MARGINAL), (27.2, MARGINAL),
            (27.3, ACIMA), (32.2, ACIMA),
            (32.3, OBESO), (40.0, OBESO),
        ]
        for imc, esperado in casos:
            with self.subTest(sexo="F", imc=imc):
                self.assertEqual(imcDe("F", imc), esperado)

    def testeHomens(self):
        casos = [
            (20.6, ABAIXO), (20.7, NORMAL), (26.3, NORMAL),
            (26.4, MARGINAL), (27.7, MARGINAL),
            (27.8, ACIMA), (31.0, ACIMA),
            (31.1, OBESO), (40.0, OBESO),
        ]
        for imc, esperado in casos:
            with self.subTest(sexo="M", imc=imc):
                self.assertEqual(imcDe("M", imc), esperado)

    def testeSexoInvalido(self):
        with self.assertRaises(ValueError):
            imcDe("X", 22.0)


if __name__ == '__main__':
    unittest.main()
