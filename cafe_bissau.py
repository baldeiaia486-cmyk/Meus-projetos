print("=== CAFÉ BISSAU ===")
preco = int(input("Quanto custa 1 café? (em FCFA): "))
por_dia = int(input("Quantos cafés bebes por dia? "))

total_dia = preco * por_dia
total_semana = total_dia * 7
total_mes = total_dia * 30

print(f"\nPor dia: {total_dia} FCFA")
print(f"Por semana: {total_semana} FCFA")
print(f"Por mês: {total_mes} FCFA")

if total_mes > 15000:
    print("Eita, dá pra comprar um livro com isso!")
else:
    print("Tá tranquilo, aproveita!")
