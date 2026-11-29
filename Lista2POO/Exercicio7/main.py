from model.Sistema import Sistema


def principal():
    sistema = Sistema()
    sistema.carregarArquivo("usuarios.txt")
    tentativas = [("ana", "1234"), ("ana", "errada"), ("bruno", "admin"), ("carla", "abcd")]
    for login, senha in tentativas:
        usuario = sistema.entrar(login, senha)
        if usuario is None:
            print(f"Acesso negado para {login}")
        else:
            print(f"Bem-vindo, {usuario.getNome()} ({usuario.tipo()})")
            print(usuario.menu())


if __name__ == '__main__':
    principal()
