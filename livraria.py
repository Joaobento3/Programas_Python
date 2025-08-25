livros = {
    
}


def adicionar_livro():
    titulo_livro = input("\nInforme o título do livro que deseja adicionar: ").strip()
    quantidade_livro = int(input("Informe a quantidade de livros que deseja adicionar: "))

    if titulo_livro and quantidade_livro:
        livros["titulo"] = titulo_livro
        livros["quantidade"] = quantidade_livro

        if titulo_livro in livros["titulo"]:
            livros["quantidade"] += quantidade_livro
    

            print("\nEstoque atualizado com sucesso!\n")
            return
        
        else:
            pass
    
    else:
        print("\nO campo não pode ser nulo, tente novamente\n")
        return



def remover_unidades():
    titulo_remov = input("Informe o título do livro que deseja remover: ").strip()
    quantidade_remov = int(input("Informe a quantidade de livros que deseja remover: "))

    if titulo_remov and quantidade_remov:
        if livros["quantidade"] <= 0:
            print(f"\nO estoque de {titulo_remov} está zerado.")
            return

        else:
            del livros["titulo"]
            livros["quantidade"] - quantidade_remov
            print("\nUnidades removidas com sucesso!\n")
            return
        
    else:
        print("\nO campo não pode estar vazio, tente novamente.\n")
        return



def consultar_quantidade():
    consulta = input("Digite o título do livro que deseja consultar a quantidade em estoque: ")

    if consulta:
        if consulta in livros:
            print(f"\nA quantidade em estoque é de: {livros['quantidade']}.\n")

        else:
            print(f"\nO livro não está em estoque.\n")

            

    else:
        print("\nO campo não pode estar vazio, tente novamente.\n")


def mostrar_todos():
    if not livros:
        print("\nEstoque vazio\n")
        return
    
    print("\nLivros em estoque:\n")
    for titulo in sorted(livros.keys()):
        print(f"\n{titulo}: {livros['titulo']}\n")




def main():
    while True:
        print("\n===ESTOQUE LIVRARIA===\n")
        print("1. Adicionar um livro ao estoque")
        print("2. Remover unidades de um livro")
        print("3. Consultar quantidade de um livro")
        print("4. Mostrar todos o livros")
        print("5. Sair")


        opcao = input("\nDigite a opção:")

        if opcao == "1":
            adicionar_livro()


        elif opcao == "2":
            remover_unidades()


        elif opcao == "3":
            consultar_quantidade()


        elif opcao == "4":
            mostrar_todos()


        elif opcao == "5":
            print("\nEncerrando o programa, até mais.\n")
            break





if __name__ == "__main__":
    main()