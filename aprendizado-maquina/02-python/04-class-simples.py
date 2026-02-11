class CarrinhoDeCompras:
    def __init__(self):
        self.itens = {}

    def adicionar_item(self, item, preco):
        self.itens[item] = preco
        print(f"{item} => R$ {preco:.2f} - adicionando ao carrinho")

    def calcular_total(self):
        total=sum(self.itens.values())
        return total