print("calculadora simple")
numero1 = int(input("ingrese el numero1:"))
numer2 = int(input("ingrese el numero2:"))
signo = input("ingrese el signo:")


suma = numero1 + numer2
resta = numero1 - numer2
multiplicar = numero1 * numer2
division = numero1 / numer2

if signo == "suma":
    print(suma)
if signo == "resta":
    print(resta)
if signo == "multiplicar":
    print(multiplicar)
if signo == "division":
    print(division)
    