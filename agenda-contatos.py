def cadastrar_contato(lista):
    
    print("\nAdicionar contato:")
    nome = input("Digite o nome: ").lower().strip()
    telefone = input("Digite o número de telefone: ").lower().strip()
    email = input("Digite o email: ").lower().strip()
    tag = input("Digite o apelido: ").lower().strip()
    
    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "tag": tag
    }
    
    lista.append(contato)
    print("\nContato adicionado à agenda.")
    
def mostrar_contatos(lista):
    
    if len(lista) == 0:
        print("Agenda vazia!")
        return
    else:
        for contato in lista:
            print("---------")
            print("Nome: ", contato["nome"])
            print("Telefone: ", contato["telefone"])
            print("Email: ", contato["email"])
            print("Tag: ", contato["tag"])
            
def buscar_por_nome(lista):
    if len(lista) == 0:
        return []
        
    procura = input("Por qual nome deseja procurar? ").lower().strip()
    
    encontrou = []
    
    for contato in lista:
        if procura.lower() == contato["nome"].lower().strip():
            encontrou.append(contato)
            
    return encontrou   

def buscar_por_tag(lista):
    if len(lista) == 0:
        return []
        
    procura = input("Por qual tag deseja procurar? ").lower().strip()
    
    encontrou = []
    
    for contato in lista:
        if procura == contato["tag"].lower().strip():
            encontrou.append(contato)
            
    return encontrou  
        
def remover_por_nome(lista):
    if not lista:
        print("Agenda vazia.")
        return

    nome = input("Qual contato deseja remover? ").lower().strip()

    for contato in lista:
        if contato["nome"].lower() == nome.lower():
            confirmacao = input("Tem certeza? (sim / nao): ").lower().strip()

            if confirmacao == "sim":
                lista.remove(contato)
                print("Contato removido.")
            else:
                print("Operação cancelada.")
            return

    print("Contato não encontrado.")

            
#--------- MENU -------------

agenda = []

while True:
    
    print("\nBem vindo à agenda de contatos!")
    print("1 - Adicionar contato.")
    print("2 - Mostrar contatos.")
    print("3 - Buscar por contato.")
    print("4 - Buscar por Tag.")
    print("5 - Remover por nome.")
    print("0 - Sair")
    opcao = input("Digite uma opção: ")
    
    if opcao == "1":
        cadastrar_contato(agenda)
    
    elif opcao == "2":
        mostrar_contatos(agenda)
        
    elif opcao == "3":
        resultados = buscar_por_nome(agenda)
        quantidade = len(resultados)
        
        if quantidade == 0:
            print("Nenhum contato encontrado.")
        else:
            print(f"\n{quantidade} contato(s) encontrado(s):")
            for contato in resultados:
                print("Nome: ", contato["nome"])
                print("Telefone: ", contato["telefone"])
                print("Email: ", contato["email"])
                print("Tag: ", contato["tag"])
                
    elif opcao == "4":
        resultados = buscar_por_tag(agenda)
        quantidade = len(resultados)
        
        if quantidade == 0:
            print("Tag não encontrada.")
        else:
            print(f"\n{quantidade} contato(s) encontrado(s):")
            for contato in resultados:
                print("Nome: ", contato["nome"])
                print("Telefone: ", contato["telefone"])
                print("Email: ", contato["email"])
                print("Tag: ", contato["tag"])
                
    elif opcao == "5":
        remover_por_nome(agenda)
        
    elif opcao == "0":
        print("Fechando agenda.")
        break
    else:
        print("Opção inválida.")