estoque={}
def adicionar_produto():
    produto=input("nome do produto: ").strip().title()
    quantidade=int(input("quantidade inicial: "))
    estoque[produto]=quantidade
    print(f"{produto} adicionado com {quantidade} unidades.")
def ver_estoque():
    print("\nEstoque atual: ")
    if not estoque:
        print("Estoque vazio.")
    else:
        for produto, quantidade in estoque.items():
            print(f"{produto}: {quantidade} unidades")
def atualizar_quantidade():
    produto=input("produto a atualizar: ").strip().title()
    if produto in estoque:
        nova_qtd=int(input("nova quantidade: "))
        estoque[produto]=nova_qtd
        print(f"Estoque do {produto} atualizado para {nova_qtd} unidades.")
    else:
        print("produto nao encontrado")
def verificar_disponibilidade():
    produto=input("produto a verificar: ").strip().title()
    if produto in estoque:
        if estoque[produto] >0:
            print(f"{produto} está disponivel({estoque[produto]} unidades).")
        else:
            print(f"{produto} esgotado")
    else:
        print("produto nao encontrado")
def menu():
    while True:
        print("\n====MENU===")
        print("1- adicionar produto")
        print("2- ver estoque")
        print("3- Atualizat estoque")
        print("4- verificar disponibilidade")
        print("5- sair")
        opcao=input("escolha uma opção: ")
        if opcao=="1":
            adicionar_produto()
        elif opcao=="2":
            ver_estoque()
        elif opcao=="3":
            atualizar_quantidade()
        elif opcao=="4":
            verificar_disponibilidade()
        elif opcao=="5":
            print("encerrando o programa")
            break
        else:
            print("opção invalida! tente novamente")
menu()
