from model.Produto import Produto


class Estoque:

    def __init__(self):
        self.__produtos = []

    def getProdutos(self):
        return self.__produtos

    def addProduto(self, produto):
        self.__produtos.append(produto)

    def carregarArquivo(self, nomeArquivo):
        # se o arquivo nao existir o FileNotFoundError sobe para o main
        with open(nomeArquivo, "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

        carregados = 0
        for i in range(len(linhas)):
            numeroLinha = i + 1
            campos = linhas[i].strip().split(";")

            if len(campos) < 4:
                print("Linha " + str(numeroLinha) + " ignorada: campos incompletos")
                continue

            try:
                preco = float(campos[2])
            except ValueError:
                print("Linha " + str(numeroLinha) + " ignorada: preço inválido")
                continue

            try:
                codigo = int(campos[0])
                quantidade = int(campos[3])
            except ValueError:
                print("Linha " + str(numeroLinha) + " ignorada: código ou quantidade inválidos")
                continue

            self.addProduto(Produto(codigo, campos[1], preco, quantidade))
            carregados = carregados + 1

        return carregados

    def valorTotal(self):
        total = 0.0
        for produto in self.__produtos:
            total = total + produto.valorEmEstoque()
        return total

    def produtoMaisCaro(self):
        maisCaro = None
        for produto in self.__produtos:
            if maisCaro is None or produto.getPreco() > maisCaro.getPreco():
                maisCaro = produto
        return maisCaro

    def gravarRelatorio(self, nomeArquivo):
        with open(nomeArquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("RELATORIO DE ESTOQUE\n")
            for p in self.__produtos:
                linha = (str(p.getCodigo()) + " - " + p.getNome() + ": " + str(p.getQuantidade())
                         + " x R$ " + format(p.getPreco(), ".2f")
                         + " = R$ " + format(p.valorEmEstoque(), ".2f"))
                arquivo.write(linha + "\n")
            arquivo.write("TOTAL: R$ " + format(self.valorTotal(), ".2f") + "\n")
