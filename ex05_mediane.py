a = int(input("1er nombre : "))
b = int(input("2eme nombre : "))
c = int(input("3eme nombre : "))

nombres = [a, b, c]
nombres.sort()

print("Médiane des nombres rentrés:")
print(nombres[1])