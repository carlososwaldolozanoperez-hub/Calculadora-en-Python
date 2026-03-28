#HOLAAAA PROFEEEE
valor1 = float(input("Ingresa el primer número: "))
valor2 = float(input("Ingresa el segundo número: "))
print("Calculadora")
print("1.- suma")
print("2.- resta")
print("3.- multiplicación")
print("4.- división")
operación = input("elige una operación según su numeración: ")
if (operación == "1"):
    resultado = valor1 + valor2
    print(resultado)
elif (operación == "2"):
    resultado = valor1 - valor2
    print(resultado)
elif (operación == "3"):
    resultado = valor1 * valor2
    print(resultado)
elif (operación == "4"):
    resultado = valor1 / valor2
    if (valor2 != 0):
        print(resultado)
    else: 
        print("¡ERROR! El segundo número es cero por lo tanto, la operación es indeterminada :(")
else:
    print("números no validos")