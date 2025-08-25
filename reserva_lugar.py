assentos = [False, False, False, False, False, False, False, False, False, False]


def reservar_assento():
    assento = int(input("Digite qual assento deseja ocupar (1-10): "))

    if 1 <= assento <= 10:
        if assentos[assento - 1] == False:
            assentos[assento - 1] = True
            print(f"\nAssentos {assento} reservado com sucesso.\n")
        else:
            print(F"\nAssento {assento} já está ocupado.\n")

    else:
        print("\nNúmero de assento inválido!\n")


def liberar_assento():
    assento = int(input("Digite qual assento deseja liberar (1-10): "))

    if 1 <= assento <= 10:
        if assentos[assento - 1] == True:
            assentos[assento - 1] = False
            print(f"znAssentos {assento} liberado com sucesso.\n")
        else:
            print(F"\nAssento {assento} já está livre.\n")

    else:
        print("\nNúmero de assento inválido!\n")


def mostrar_mapa():
    print("\nMapa de ocupação dos assentos: \n")
    for i in range(10):
        if assentos[i] == True:
            staus = "Ocupado"
        else:
            status = "Livre"
        print(f"Assento {i + 1}: {status}")
    print()



def main():
    while True:
        print("\n===Controle Sala de cinema===\n")
        print("1- Reservar assento")
        print("2- Liberar assento")
        print("3- Mostrar mapa de ocupação")
        print("4- Sair")

        opcao = int(input("\nEscolha uma opção (1-4): \n"))

        if opcao == "1":
            reservar_assento()
        elif opcao == "2":
            liberar_assento()
        elif opcao == "3":
            mostrar_mapa()
        elif opcao == "4":
            print("\nSaindo do programa.\n")
            break
        else:
            print("\nOpção inválida, tente novamente.\n")
    


if __name__ == "__main__":
    main()