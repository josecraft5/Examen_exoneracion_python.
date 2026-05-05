#Opcion C
import random

Usuario = input("Usuario: ")
tipo = int(input("Tipo(Pesas=1, Cardio=2): "))

while tipo < 1 or tipo > 2:
    tipo = int(input("Error. Digita Tipo(Pesas=1, Cardio=2): "))

class Pesas:
    def __init__(self):
        self.nombre = "Pesas"
        self.xp = 10
    def request_kg(self):
        kg = int(input("Kilogramos: "))
        while kg<0:
            kg = int(input("Error Valor invalido, Kilogramos: "))
        return kg
    def xp_message(self):
        print(f"Ejercicio Registrado !! +{self.xp} XP")
    def xp(self):
        return self.xp

class Cardio(Pesas):
    def __init__(self):
        self.nombre = "Cardio"
        self.xp = 20
    def request_min(self):
        min = int(input("Minutos: "))
        while min<0:
            min = int(input("Error Valor invalido, Kilogramos: "))
        return min


Minutos_kg = []
xp_ls = []

def registrar_ejercicio():
    if tipo == 1:
        pesas = Pesas()
        kg = pesas.request_kg()
        pesas.xp_message()
        Minutos_kg.append(kg)
        xp_ls.append(pesas.xp)

    elif tipo == 2:
        cardio = Cardio()
        minutos = cardio.request_min()
        cardio.xp_message()
        Minutos_kg.append(minutos)
        xp_ls.append(cardio.xp)
        
def historial():
    print("====Historial=====")
    if tipo == 1:
        for i, kg in enumerate(Minutos_kg):
            print(f"Ejercicio {i+1}: {kg} Kg")
    elif tipo == 2:
        for i, kg in enumerate(Minutos_kg):
            print(f"Ejercicio {i+1}: {kg} Min")

def total():
    if tipo == 1:
        print(f"Total: {sum(Minutos_kg)} kg")
    elif tipo == 2:
        print(f"Total: {sum(Minutos_kg)} Min")
    
def promedio():
    if tipo == 1:
        print(f"Promedio: {sum(Minutos_kg)/len(Minutos_kg)} kg")
    elif tipo == 2:
        print(f"Promedio: {sum(Minutos_kg)/len(Minutos_kg)} Min")


def ver_perfil():
    print(f"====Perfil de {Usuario}====")
    print(f"Usuario: {Usuario}")
    if tipo == 1:
        print("Tipo: Pesas")
    else:
        print("Tipo: Cardio")
    print(f"XP: {sum(xp_ls)}")
    print(f"Ejercicios: {len(Minutos_kg)}")


def frase_motivacional():
    quotes = [
        "Just Do iT.",
        "Es mejor hacer algo a no hacer nada",
        "Hoy entrenas luego llegan los resultados.",
        "La disciplina ganava la motivacion.",
        "El verdadero fracaso es no intentar que fallar habiendolo intentado.",
        "Muy bien :)",
        "Tu única competencia eres tú mismo bro."
    ]
    return random.choice(quotes)

def menu():
    print("\n===== MENU =====")
    print("1. Registrar ejercicio")
    print("2. Ver historial")
    print("3. Ver total")
    print("4. Ver promedio")
    print("5. Ver perfil")
    print("6. Frase motivacional")
    print("7. Terminar")

def main():
    opcion = 0

    while opcion != 7:
        menu()

        opcion = int(input("Elige una opcion: "))

        while opcion < 1 or opcion > 7:
            opcion = int(input("Error. Elige una opcion entre 1 y 7: "))

        if opcion == 1:
            registrar_ejercicio()

        elif opcion == 2:
            historial()

        elif opcion == 3:
            total()

        elif opcion == 4:
            promedio()

        elif opcion == 5:
            ver_perfil()

        elif opcion == 6:
            print(frase_motivacional())

        elif opcion == 7:
            print("Cerrando programa...")


main()