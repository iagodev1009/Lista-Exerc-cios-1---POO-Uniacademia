from model.Funcionario import Funcionario


def principal():
    f = Funcionario("Ana", 3000.0, 500.0, 200.0)
    print(f.calcularSalarioLiquido())
    f.setSalarioBruto(3500.0)
    print(f.calcularSalarioLiquido())

    g = Funcionario("Bruno", 2500.0, 0.0, 100.0)
    print(g.getNome(), g.calcularSalarioLiquido())
    g.setSalarioBruto(2800.0)
    print(g.getNome(), g.calcularSalarioLiquido())


if __name__ == '__main__':
    principal()
