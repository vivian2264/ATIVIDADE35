# O usuário informa sua categoria de cliente (bronze, prata, ouro, diamante) e o valor da compra.

# Bronze: sem desconto

# Prata: 5%

# Ouro: 10%

# Diamante: 15%
# Calcule e mostre o valor final com desconto.
categoria = input("Informe sua categoria (bronze, prata, ouro, diamante): ").strip().lower()
valor_compra = float(input("Informe o valor da compra: R$ "))
descontos = {
    "bronze": 0.00,
    "prata": 0.05,
    "ouro": 0.10,
    "diamante": 0.15
}
if categoria in descontos:
    desconto = descontos[categoria]
    valor_desconto = valor_compra * desconto
    valor_final = valor_compra - valor_desconto

    print(f"\nCategoria: {categoria.capitalize()}")
    print(f"Desconto aplicado: R$ {valor_desconto:.2f}")
    print(f"Valor final com desconto: R$ {valor_final:.2f}")
else:
    print("\nCategoria inválida. Nenhum desconto aplicado.")
    print(f"Valor total da compra: R$ {valor_compra:.2f}")