print("======================")
print("    MI CALCULADORA    ")
print("======================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.suma")
    print("2.resta")
    print("3.multiplicación")
    print("4.divión")
    print("5.potencia")
    print("6.radicación")
    print("7.salir")
    print("-----------------------")

    opción =input("Elige una opción: ")

    if opción == "1":
        num1 =input("Ingresa el primer número: ")
        num1 =int(num1)
        num2 =input("Ingrese el segundo número: ")
        num2 =int(num2)
        print("El resultado de la suma es:", num1 + num2)

    elif opción == "2":
        num1 =input("Ingresa el primer número: ")
        num1 =int(num1)
        num2 =input("Ingrese el segundo número: ")
        num2 =int(num2) 
        print("El resultado de la resta es:", num1 - num2)

    elif opción == "3":
        num1 =input("Ingrese el primer número: ")
        num1 =int(num1)
        num2 =input("Ingrese el segundo número: ")
        num2 =int(num2)
        print("El resultado de la multiplicación es:", num1 * num2)

    elif opción == "4":
        num1 =input("Ingrese el primer número: ")
        num1 =int(num1)
        num2 =input("Ingrese el segundo número: ")
        num2 =int(num2)
        print("El resultado de la división es:", num1 / num2 )

    elif opción == "5":
        num1 = input("Ingrese el primer número: ")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número: ")
        num2 = int(num2)
        print("El resultado de la potencia es:", num1 ** num2)

    elif opción == "6":
        num1 = input("Ingrese el primer número: ")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número: ")
        num2 = int(num2)
        print("El resultado de la radicación es:", num1 ** (1/num2))

    elif opción == "7":
        print("¡GRACIAS POR USAR LA CALCULADORA!")
        break

    else:
        print("Opción incorrecta. Intenta nuevamente.")

print("===================================")
print("           ¡HASTA PRONTO!")
print("===================================")        




