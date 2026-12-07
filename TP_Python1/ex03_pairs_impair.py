nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)

pairs = 0
impairs = 0

for nombre in nombres:
    if nombre % 2 == 0:
        pairs = pairs + 1
    else:
        impairs = impairs + 1

print("nombre paires:", pairs)
print("nombre impairs:", impairs)