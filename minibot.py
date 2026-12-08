# MiniBot - bot chiquito en Python, de cero
# Frase para abrir: "MiniBot te saluda, te pregunta que programa quieres y te contesta, sin cerrarse, hasta que escribes salir."
# Datos: tu nombre, el programa que quieres, y cada mensaje que escribes
# Pantalla: la consola, con input y print
# Logica: saluda, pregunta, repite con while, contesta hola y adios, y se sale con salir
# Para correrlo: python minibot.py


def saludar(nombre):
    print("Bot: hola", nombre)


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


# Parte 1: pregunta tu nombre y te saluda
nombre = input("¿Cómo te llamas? ")
saludar(nombre)

# Parte 2: pregunta qué programa quieres
programa = input("¿Qué programa quieres? ")
print("Vamos a hacer:", programa, "paso a paso")

# Parte 6: MiniBot ya suma (demo: 2 + 3 = 5)
print("Bot: 2 + 3 =", sumar(2, 3))

# Parte 7: MiniBot ya resta (demo: 5 - 2 = 3)
print("Bot: 5 - 2 =", restar(5, 2))

# Parte 8: MiniBot ya multiplica (demo: 2 x 3 = 6)
print("Bot: 2 x 3 =", multiplicar(2, 3))

# Parte 3: repite siempre, no se cierra
while True:
    mensaje = input("Tú: ")
    if mensaje == "salir":
        break
    # Parte 4: contesta hola y adios
    elif mensaje == "hola":
        print("Bot: hola, ¿qué programa quieres?")
    elif mensaje == "adios":
        print("Bot: hasta luego")
    else:
        print("Bot: te ayudo con", mensaje)

print("Bot: MiniBot se cerró. Hasta luego.")

# Al final: el banco ficticio, pura clase, no es un banco real
banco = "Banco XXX"
print("Banco:", banco)
