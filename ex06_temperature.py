temperature = input("Entrer une température en Celcius ou Farenheit à convertir : ")

unite = temperature.strip
unite = temperature[-1].upper()
valeur = float(temperature[:-1])

if unite == "F":
    resultat = (valeur - 32) * 5 / 9
    print(f"La température en Celsius est de {resultat:g} degrés.")

elif unite == "C":
    resultat = valeur * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {resultat:g} degrés.")

else:
    print("L'unité n'est pas encore prise en compte ou est incorrecte. Veuillez rentrer une nouvelle température de la forme : ( 20C / 100F )")