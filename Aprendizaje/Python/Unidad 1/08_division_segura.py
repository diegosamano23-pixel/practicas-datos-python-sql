try:
    num1 = float(input("Ingrese el dividendo: "))
    num2 = float(input("Ingrese el divisor: "))
    if num2 != 0:
        resultado = num1/num2
        print("El resultado de la división es:", resultado)
    else:
        print("Error: No se puede dividir entre cero.")

except ValueError:
    print("Error: Alguna entrada no es un número.")
