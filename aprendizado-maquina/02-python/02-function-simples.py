# Identação é fundamental
def adicionar_item(carrinho, item, preco):
    carrinho[item] = preco
    print(f'"{item}" => {preco} - adicionado ao carrinho')

    if(preco>100):
        print("cupom de desconto disponível")
meu_carrinho = {}
adicionar_item(meu_carrinho, "Notebook", 1500)
adicionar_item(meu_carrinho, "Mouse", 50)
adicionar_item(meu_carrinho, "Teclado", 200)

print(meu_carrinho)