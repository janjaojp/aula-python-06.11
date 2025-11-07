pacientes={}
def adicionar_pacientes():
    nome=input("nome do paciente: ").strip().title()
    if nome in pacientes:
        print(f"{nome} ja esta cadastardo")
        return
    try:
        peso=float(input("Peso(kg): "))
        altura=float(input("altura(m): "))
        if peso<=0 or altura<=0:
            print("peso e altura devem ser maiores que zero")
            return
        pacientes[nome]={"peso":peso, "altura":altura}
        print(f"Paciente {nome} cadastrado com sucesso!")
    except ValueError:
        print("Erro: digite valores numericos validos para peso e altura.")
def ver_pacientes():
    print("\n===LISTA DE PACIENTES===")
    if not pacientes:
        print("nenhum paciente cadastardo.")
    else:
        for nome, dados in pacientes.items():
            imc=dados["peso"]/(dados["altura"]**2)
            print(f"{nome}-{dados["peso"]}kg \ altura: {dados["altura"]}m \ IMC: {imc:.2f}")
def atualizar_dados():
    nome=input("nome do paciente a atualizar: ").strip().title()
    if nome not in pacientes:
        print("pacinete nao encontrado")
        return
    try:
        novo_peso=float(input("Novo Peso(kg): "))
        nova_altura=float(input("Nova altura(m): "))
        pacientes[nome]["peso"]=novo_peso
        pacientes[nome]["altura"]=nova_altura
        print(f"Dados de {nome} atualizados com sucesso")
    except ValueError:
        print("Erro: digite valores validos")
def calcular_imc():
    nome=input("nome do paciente: ").strip().title()
    if nome not in pacientes:
        print("pacinete nao encontrado")
        return
    peso=pacientes[nome]["peso"]
    altura=pacientes[nome]["altura"]
    imc=peso/(altura**2)
    print(f"\nResultado de {nome}: ")
    print(f"Peso: {peso}kg \ Altura: {altura}m \ IMC:{imc:.2f}")
    if imc < 18.5:
        print("Classificação: Abaixo do peso")
    elif imc < 25:
        print("Classificação: Peso normal")
    elif imc < 30:
        print("Classificação: Sobrepeso")
    else:
        print("Classificação: Obesidade")
def menu():
    while True:
        print("\n===MENU NUTRICIONAL===")
        print("1- Adicionar paciente")
        print("2- Ver Pacientes")
        print("3- Atualizar dados do paciente")
        print("4- Calcular IMC do paciente")
        print("5- Sair")
        opcao=input("escolha uma opção: ").strip()
        if opcao=="1":
            adicionar_pacientes()
        elif opcao=="2":
            ver_pacientes()
        elif opcao=="3":
            atualizar_dados()
        elif opcao=="4":
            calcular_imc()
        elif opcao=="5":
            print("encerrando o sistema nutricional... Até Logo!")
            break
        else:
            print("opção invalida! Digite um numero de 1 a 5")
menu()

