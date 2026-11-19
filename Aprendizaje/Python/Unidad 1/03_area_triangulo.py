def area_triangulo(b, h):
    return (b*h)/2

b = float(input("Ingrese la base del triángulo: "))
h = float(input("Ingrese la altura del triángulo: "))
r = area_triangulo(b, h)
print("El área del triángulo es:", r)
