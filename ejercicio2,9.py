temperatura = float(input("Ingrese la temperatura: "))

if temperatura < 10:
    print("Frío")
elif temperatura <= 25:
    print("Templado")
else:
    print("Caluroso")