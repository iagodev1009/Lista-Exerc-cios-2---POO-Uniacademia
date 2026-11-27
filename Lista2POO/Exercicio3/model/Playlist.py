class Playlist:
    def __init__(self, nome):
        self.__nome = nome
        self.__musicas = []

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def addMusica(self, musica):
        for m in self.__musicas:
            if m.getTitulo() == musica.getTitulo() and m.getArtista() == musica.getArtista():
                return False
        self.__musicas.append(musica)
        return True

    def removeMusica(self, titulo):
        for m in self.__musicas:
            if m.getTitulo() == titulo:
                self.__musicas.remove(m)
                return True
        return False

    def duracaoTotal(self):
        total = 0
        for m in self.__musicas:
            total = total + m.getDuracao()
        horas = total // 3600
        minutos = (total % 3600) // 60
        segundos = total % 60
        if horas > 0:
            return f"{horas}:{minutos:02d}:{segundos:02d}"
        return f"{minutos:02d}:{segundos:02d}"

    def musicaMaisLonga(self):
        maior = None
        for m in self.__musicas:
            if maior is None or m.getDuracao() > maior.getDuracao():
                maior = m
        return maior

    def musicasDoArtista(self, artista):
        titulos = []
        for m in self.__musicas:
            if m.getArtista() == artista:
                titulos.append(m.getTitulo())
        return titulos