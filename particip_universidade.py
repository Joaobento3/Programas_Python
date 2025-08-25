palestra_ia = {""}
workshop_python = {""}


def adicionar_aluno():
    nome_aluno = input("\nDigite o nome do aluno que deseja adicionar: ").strip()
    evento = input("Informe o evento que o aluno pariticipou (ia ou python): ").strip().lower()


    if nome_aluno and evento:
        if evento == "ia":
            palestra_ia.add(nome_aluno)
            print("\nAluno adicionado com sucesso!\n")

        elif evento == "python":
            workshop_python.add(nome_aluno)
            print("\nAluno adicionado com sucesso!\n")

        
        else:
            print("\nEvento não identificado, escreva o nome do evento de forma correta.\n")

    else:
        print("\nNenhum dos campos podem estar vazios, tente novamente.\n")
        return



def alunos_ambos_ev():
    alunos_ambos = palestra_ia & workshop_python
    print("Alunos que estão em ambos cursos:")

    if alunos_ambos:
        for aluno in alunos_ambos:
            print(aluno)

    else:
        print("\nNenhum aluno participou de ambos os eventos.\n")



def alunos_somente_ia():
    apenas_ia = palestra_ia - workshop_python
    print("Alunos que estão somente em IA: ")

    if apenas_ia:
        for aluno in apenas_ia:
            print(aluno)

    else:
        print("\nNenhum aluno participou somente da palestra de IA.\n")


def alunos_um_ev():
    um_ev = palestra_ia | workshop_python
    print("Alunos que participaram de pelo menos um evento:")

    if um_ev:
        for aluno in um_ev:
            print(aluno)

    else:
        ("\nNenhum aluno participou de eventos.\n")


def verif_participacao():
    nome_verif = input("\nInforme o nome do aluno a verificar:\n").strip()


    if nome_verif:
        if nome_verif in palestra_ia and workshop_python:
            print("O aluno participou de ambos os eventos.")


        elif nome_verif in palestra_ia:
            print("O aluno participou apenas da palestra IA.")


        elif nome_verif in workshop_python:
            print("O aluno participou apenas do workshop  de Python.")


        else:
            print("O aluno não participou de nenhum evento.")

    else:
        print("\nO campo não pode estar vazio, tente novamente.\n")
        return





def main():
    while True:
        print("\n===EVENTOS ACADÊMICOS===\n")
        print("1. Adicionar aluno a um evento")
        print("2. Alunos que participaram em ambos os eventos")
        print("3. Alunos que participaram somente da palestrta de IA")
        print("4. Alunos que pariticiparam de pelo menos um evento")
        print("5. Verificar participação de um aluno")
        print("6. Sair")


        opcao = input("\nEscolha uma opção (1-6):")

        if opcao == "1":
            adicionar_aluno()

        
        elif opcao == "2":
            alunos_ambos_ev()


        elif opcao == "3":
            alunos_somente_ia()


        elif opcao == "4":
            alunos_um_ev()


        elif opcao == "5":
            verif_participacao()


        elif opcao == "6":
            print("\nEncerrando o programa, até logo.\n")
            break

        
        else:
            print("\nOpção inválida, tente novamente.\n")


if __name__ == "__main__":
    main()