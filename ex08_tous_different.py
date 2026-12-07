def tous_differents(nombres):
    nombres_present = []

    for nombre in nombres:
        if nombre in nombres_present:
            return False

        nombres_present.append(nombre)

    return True


print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))