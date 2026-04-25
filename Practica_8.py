def calculo_nuevo_precio(precio_anterior, porcentaje):
    return (precio_anterior + (precio_anterior * porcentaje / 100))
print(calculo_nuevo_precio(100, 20))
            