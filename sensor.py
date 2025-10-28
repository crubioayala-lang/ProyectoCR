# importar las librerias
impot random # libreria que permite generar números aleatorios
import time # libreria que permite manejar el tiempo

# mostrar un mensaje al inicio del programa
print("simulador de temperatura")
print("------------------------")

# Hacemos temperaturas de la lecturas simuladas
for vueltas in range(10):
    temperatura = random.randint(20, 100) # genero numeros  entre 20 y 100 como si fuera la temperatura medida en un sensor
    print(f"lectura {vueltas + 1}: {temperatura}"C")
    if temperatura > 80:
        print("Alerta: Temperatura alta")


        time.sleep(1) # paso de 3 segundos apra la siguiente lectura

        print("Fin de la simulación")


