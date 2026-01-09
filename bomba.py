# Configuração inicial
preco_litro = 5.80

print("--- SISTEMA DE ABASTECIMENTO (PYTHON) ---")

# Entrada de dados (input sempre lê texto, por isso usamos float para números)
try:
    valor_pago = float(input("Quanto você quer abastecer em R$? "))

    if valor_pago > 0:
        litros = valor_pago / preco_litro
        
        # O 'f' antes das aspas permite colocar variáveis dentro do texto com { }
        # o :.2f serve para mostrar apenas 2 casas decimais
        print(f"\nSucesso!")
        print(f"Você abasteceu: {litros:.2f} litros.")
        print(f"Total a pagar: R$ {valor_pago:.2f}")
    else:
        print("Valor inválido. Digite um número maior que zero.")

except ValueError:
    print("Erro: Por favor, digite apenas números (use ponto em vez de vírgula).")