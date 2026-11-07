class Turma:
    def __init__(self, codigo, professor, disciplina):
        self.__codigo = codigo
        self.__professor = professor
        self.__disciplina = disciplina
        self.__alunos = []

    def getCodigo(self):
        return self.__codigo

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getProfessor(self):
        return self.__professor

    def getDisciplina(self):
        return self.__disciplina

    def getAlunos(self):
        return list(self.__alunos)

    def addAluno(self, aluno):
        self.__alunos.append(aluno)

    def removeAluno(self, aluno):
        self.__alunos.remove(aluno)

    def nomeProfessor(self):
        return self.__professor.getNome()

    def nomesAlunos(self):
        return [a.getNome() for a in self.__alunos]

    def alunoEstaNaTurma(self, aluno):
        return aluno in self.__alunos
