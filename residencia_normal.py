ef calcular_conta_normal():
    try:
        # 1. Entrada de dados
        consumo = float(input("Digite o consumo de água (em m³): "))
        valor_total = 0

        # 2. Estrutura de decisão (Lógica de faixas)
        if consumo <= 10:
            # Tarifa fixa para o consumo mínimo
            valor_total = 22.38
        elif consumo <= 20:
            # Tarifa por m³ para a segunda faixa
            valor_total = consumo * 3.50
        elif consumo <= 50:
            # Tarifa por m³ para a terceira faixa
            valor_total = consumo * 8.75
        else:
            # Tarifa por m³ para consumo acima de 50m³
            valor_total = consumo * 9.64

        # 3. Saída formatada
        print(f"\n--- Detalhamento da Conta ---")
        print(f"Consumo registrado: {consumo} m³")
        print(f"Valor total a pagar: R$ {valor_total:.2f}")

    except ValueError:
        print("Erro: Por favor, insira um valor numérico válido.")

# Chama a função para executar o programa
calcular_conta_normal()
