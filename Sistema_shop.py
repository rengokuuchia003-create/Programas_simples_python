carrinho = []
lista_produtos = [
    "Processador Intel i5",
    "Processador Intel i7",
    "Processador Ryzen 5",
    "Processador Ryzen 7",
    "Placa de Video RTX 4060",
    "Placa de Video RTX 4070",
    "Placa de Video RTX 5080",
    "Placa de Video RX 7700 XT",
    "Placa Mae B550",
    "Placa Mae B650",
    "Memoria RAM 8GB",
    "Memoria RAM 16GB",
    "Memoria RAM 32GB",
    "SSD 240GB",
    "SSD 480GB",
    "SSD 1TB",
    "HD 1TB",
    "HD 2TB",
    "Fonte 500W",
    "Fonte 750W",
    "Gabinete Gamer",
    "Cooler RGB",
    "Water Cooler 240mm",
    "Monitor 24 Polegadas",
    "Monitor 27 Polegadas",
    "Teclado Gamer",
    "Mouse Gamer",
    "Mousepad Grande",
    "Headset Gamer",
    "Microfone USB",
    "Webcam HD",
    "Caixa de Som",
    "Notebook Gamer",
    "Notebook Empresarial",
    "Pendrive 32GB",
    "Pendrive 64GB",
    "Cartao de Memoria 128GB",
    "Adaptador Wi-Fi",
    "Roteador",
    "Switch de Rede",
    "Cabo HDMI",
    "Cabo DisplayPort",
    "Cadeira Gamer",
    "Mesa Gamer",
    "Controle Xbox",
    "Controle PlayStation",
    "Hub USB",
    "Estabilizador",
    "Nobreak",
    "Kit Upgrade Completo"
]

def acao():
    while True:
        print("\nBem-vindo à Marcio's games!")
        print("1. Ver produtos")
        print("2. Adicionar produto ao carrinho")
        print("3. Ver carrinho")
        print("4. Finalizar compra")
        print("5. Sair")

        escolha = input("Escolha uma opção: ").lower()

        if escolha == "1":
            print("Produtos disponíveis:")
            for produto in lista_produtos:
                print(produto)

        elif escolha == "2":
            produto = input("Digite o nome do produto: ")

            for item in lista_produtos:
             if produto.lower() == item.lower():
                    carrinho.append(item)
                    print(f"{item} adicionado ao carrinho.")
                    break
            else:
                print("Produto não encontrado.")

        elif escolha == "3":
            if carrinho:
                print("Produtos no carrinho:")
                for item in carrinho:
                    print(item)
            else:
                print("O carrinho está vazio.")

        elif escolha == "4":
            if carrinho:
                print("Compra finalizada. Itens comprados:")
                for item in carrinho:
                    print(item)
                carrinho.clear()
            else:
                print("O carrinho está vazio.")

        elif escolha == "5":
            print("Obrigado por visitar a Marcio's games!")
            break

        else:
            print("Opção inválida.")

acao()