def menu():
    opcao = input("1-Cadastrar 2-Sair: ")  #alterei a ordem do menu(que estava na parte final do código), porque ele precisa rodar primeiro
    match opcao:
            case "1":
                cadastrar_veiculo()  #corrigi também alguns erros de lógica e gramática, como o "case_:" e "Print"
            case "2":
                print("Saindo")
            case _:
                print("Opção incorreta")

        

def cadastrar_veiculo():
        modelo = input("Modelo: ")
        if modelo == "":
            print("Modelo inválido")
        else:
            print("Modelo aprovado")
        placa = input("Placa: ") #corrigi também algumas linhas que estavam fora de ordem, impossibilitando o código de rodar e ameaçando a lógica de algumas estruturas
        if placa.isalpha():
            print("Placa válida") #corrigi algumas linhas que estavam sem nexo e com alguns parâmetros desnecessários
        else:
            print("Placa inválida")
        def validar_ano():
            ano = int(input("ano: "))
            if ano > 2026:
                return False #corrigi a estrutura if e else, que não estava completa
            else:
                 return True
        if validar_ano():
            print("Ano correto")
        else:
            print("Ano inválido")
        
menu()