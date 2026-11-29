from model.Cliente import Cliente
from model.Administrador import Administrador


class Sistema:

    def __init__(self):
        self.__usuarios = []

    def getUsuarios(self):
        return self.__usuarios

    def addUsuario(self, usuario):
        self.__usuarios.append(usuario)

    def carregarArquivo(self, nomeArquivo):
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

        for i in range(len(linhas)):
            numeroLinha = i + 1
            campos = linhas[i].strip().split(";")

            if len(campos) < 5:
                print("Linha " + str(numeroLinha) + " ignorada: campos incompletos")
                continue

            codigo = int(campos[0])
            nome = campos[1]
            tipo = campos[2]
            login = campos[3]
            senha = campos[4]

            if tipo == "Cliente":
                self.addUsuario(Cliente(codigo, nome, login, senha))
            elif tipo == "Administrador":
                self.addUsuario(Administrador(codigo, nome, login, senha))
            else:
                print("Linha " + str(numeroLinha) + " ignorada: tipo desconhecido")

    def entrar(self, login, senha):
        for usuario in self.__usuarios:
            if usuario.autenticar(login, senha):
                return usuario
        return None
