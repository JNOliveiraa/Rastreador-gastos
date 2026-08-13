gastos = [] # lista que vai guardar todos os gastos

def adicionar_gasto():
    print("\n--- Adicionar Gasto ---")
    descricao = input("Descrição: ")
    valor = float(input("Valor (ex: 25.50): "))
    categoria = input("Categoria (comida, transporte, lazer...): ")

    gasto = {
          "descricao": descricao,
          "valor": valor,
          "categoria": categoria
    }

    gastos.append(gasto)
    print("Gasto adicionado com sucesso!")

def mostrar_gastos():
    print("\n--- Lista de Gastos ---")
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
        return

    for i, gasto in enumerate(gastos, 1):
        print(f"{i}. {gasto['descricao']} - R$ {gasto['valor']:.2f} ({gasto['categoria']})")

def calcular_total():
    total = 0 
    for gasto in gastos:
        total += gasto["valor"]
    print(f"\nTotal gasto: R$ {total:2f}")

# ===== MENU PRINCIPAL =====
while True:
    print("\n===== CONTROLE DE GASTOS =====")
    print("1. Adicionar gasto")
    print("2. Ver todos os gasto")
    print("3. Ver total gasto")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_gasto()
    elif opcao == "2":
        mostrar_gastos()
    elif opcao == "3":
        calcular_total()
    elif opcao == "4":
        print("Saindo... Até mais!")
        break
    else:
        print("opcão inválida. Tente novamente.")