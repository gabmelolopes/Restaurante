pedido = []

def cardapio():
    print("CARDÁPIO\n")

    print("Pratos principais")
    print("Hamburger - R$ 55.00")
    print("Pizza - R$ 40.00\n")

    print("Entradas")
    print("Fritas - R$ 20.00")
    print("Cebola - R$ 25.00\n")

    print("Sobremesas")
    print("Sorvete - R$ 18.00")
    print("Bolo - R$ 15.00\n")

    print("Bebidas")
    print("Refrigerante - R$ 9.00")
    print("Suco - R$ 6.00\n")


def pedir():
    while True:
        print("\n1 - Pratos principais")
        print("2 - Entradas")
        print("3 - Sobremesas")
        print("4 - Bebidas")
        print("5 - Voltar ao menu")

        escolha = int(input("Digite a opção que deseja: "))

        match escolha:
            case 1:
                print("1 - Hamburger - R$ 55.00")
                print("2 - Pizza - R$ 40.00")
                decisao = int(input("Digite a opção do prato principal: "))
                quantidade = int(input("Digite a quantidade: "))

                if decisao == 1:
                    pedido.append(("Hamburger", 55.00, quantidade))
                elif decisao == 2:
                    pedido.append(("Pizza", 40.00, quantidade))
                else:
                    print("Opção inválida!")

            case 2:
                print("1 - Fritas - R$ 20.00")
                print("2 - Cebola - R$ 25.00")
                decisao = int(input("Digite a opção da entrada: "))
                quantidade = int(input("Digite a quantidade: "))

                if decisao == 1:
                    pedido.append(("Fritas", 20.00, quantidade))
                elif decisao == 2:
                    pedido.append(("Cebola", 25.00, quantidade))
                else:
                    print("Opção inválida!")

            case 3:
                print("1 - Sorvete - R$ 18.00")
                print("2 - Bolo - R$ 15.00")
                decisao = int(input("Digite a opção da sobremesa: "))
                quantidade = int(input("Digite a quantidade: "))
                if decisao == 1:
                    pedido.append(("Sorvete", 18.00, quantidade))
                elif decisao == 2:
                    pedido.append(("Bolo", 15.00, quantidade))
                else:
                    print("Opção inválida!")

            case 4:
                print("1 - Refrigerante - R$ 9.00")
                print("2 - Suco - R$ 6.00")
                decisao = int(input("Digite a opção da bebida: "))
                quantidade = int(input("Digite a quantidade: "))

                if decisao == 1:
                    pedido.append(("Refrigerante", 9.00, quantidade))
                elif decisao == 2:
                    pedido.append(("Suco", 6.00, quantidade))
                else:
                    print("Opção inválida!")

            case 5:
                print("Voltando...")
                break

            case _:
                print("Opção inválida!")


def pagar():
    if not pedido:
        print("Nenhum item foi pedido ainda!")
        return

    total = 0
    print("\n=== SEU PEDIDO ===")
    for item, preco, quantidade in pedido:
        subtotal = preco * quantidade
        total += subtotal
        print(f"{item} - {quantidade}x = R$ {subtotal:.2f}")

    print(f"\nTotal da conta: R$ {total:.2f}")


def sair():
    print("Volte sempre...")


def menu():
    while True:
        print("\nMENU")
        print("1 - Cardápio")
        print("2 - Pedir")
        print("3 - Pagar")
        print("4 - Sair")

        opc = int(input("Digite uma opção: "))
        match opc:
            case 1:
                cardapio()
            case 2:
                pedir()
            case 3:
                pagar()
            case 4:
                sair()
                break
            case _:
                print("Opção inválida!")


menu()