# 1. Datos Iniciales: Matriz con 5 filas [ID Cliente, Duración (s), Clics]
sesiones_clientes = [
      [101, 250, 12], #"Alto" Duración > 180 y Clics > 8 
    [102, 30, 5],     #"Bajo" Duración < 60              
    [103, 120, 1],    #"Bajo" Clics < 3                   
    [104, 150, 6],    #"Medio" No cumple Alto ni Bajo      
    [105, 190, 4]     #"Medio" Duración > 180 pero Clics < 8
]

# 2. Módulo: Función para calcular la clasificación de compromiso
def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# 3. Salida: Generar el informe final
print("INFORME DE COMPROMISO DE CLIENTES")
print("-" * 35)
print(f"{'ID Cliente':<15}{'Clasificación':<15}")
print("-" * 35)

for id_cliente, duracion, clics in sesiones_clientes:
    clasificacion = evaluar_compromiso(duracion, clics)
    print(f"{id_cliente:<15}{clasificacion:<15}")
    