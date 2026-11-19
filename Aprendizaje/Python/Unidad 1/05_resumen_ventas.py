ventas = [120,80,150,50,100]
s = 0;
c = 0;
for venta in ventas:
    s = s + venta
    if venta >= 100:
        c = c+1;

print("Suma de las ventas: ", s)
print("Cantidad de ventas mayores o iguales a 100: ", c)
prom = s/len(ventas)
print("Promedio de las ventas: ", prom)
