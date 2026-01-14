#importo el modulo random
import random
import os 
from colorama import init, Fore, Back, Style
init(autoreset=True)
#creo la clase ruleta 
class Ruleta:
    def __init__(self, saldo):
        #guarda el saldo del jegador
        self.saldo = saldo
        #lista de numeros del 0 al 36
        self.numeros_ruleta = [str(i) for i in range(37)]
        #diccionario con el color de cada numero 
        self.colores = {
            '0': 'verde',
            '1': 'rojo', '3': 'rojo', '5': 'rojo', '7': 'rojo', '9': 'rojo',
            '12': 'rojo', '14': 'rojo', '16': 'rojo', '18': 'rojo', '19': 'rojo',
            '21': 'rojo', '23': 'rojo', '25': 'rojo', '27': 'rojo', '30': 'rojo',
            '32': 'rojo', '34': 'rojo', '36': 'rojo',
            '2': 'negro', '4': 'negro', '6': 'negro', '8': 'negro', '10': 'negro',
            '11': 'negro', '13': 'negro', '15': 'negro', '17': 'negro', '20': 'negro',
            '22': 'negro', '24': 'negro', '26': 'negro', '28': 'negro', '29': 'negro',
            '31': 'negro', '33': 'negro', '35': 'negro'
        }

    def girar_ruleta(self):
        resultado = random.choice(self.numeros_ruleta)
        #elige el numero aleatorio 
        color = self.colores.get(resultado, 'desconocido')
        #da su color y el numero
        return resultado, color

    def jugar(self, apuesta, tipo, eleccion):
        #condicional que verifica si hay suficiente saldo 
        if apuesta > self.saldo:
            print(Fore.RED+"No tienes suficiente saldo.")
            return self.saldo

#resta la apuesta al saldo
        self.saldo -= apuesta
        #girea la ruleta
        resultado, color = self.girar_ruleta()
        print(Fore.WHITE+f"\n🎡 Resultado: {resultado} - {color}")
#inicializa la ganancia 
        ganancia = 0
        #condicoonal para las difernetes apuestas 
        #apueta un numero especifico 
        if tipo == 'numero':
            #por si apuestta un conjunto de numero s
            if isinstance(eleccion, list):
                #si se acierta alguno 
                if resultado in eleccion:
                    ganancia = apuesta * (35 / len(eleccion))
            else:
                #apuuesta a un numero y paga *35
                if resultado == eleccion:
                    ganancia = apuesta * 35

#apueta a color 
        elif tipo == 'color':
            #si se acierta paga el valor de la apuesta*2
            if color == eleccion.lower():
                ganancia = apuesta * 2

#apuesta d epar e impar 
        elif tipo == 'par_impar' and resultado not in ['0', '00']:
            num = int(resultado)
            if (num % 2 == 0 and eleccion == 'par') or (num % 2 != 0 and eleccion == 'impar'):
                #paga *2
                ganancia = apuesta * 2
#si hay ganancia,se añade al saldo
        if ganancia > 0:
            self.saldo += ganancia
            print(Fore.GREEN+f"Enhorabuenaaa! Ganancia: {round(ganancia - apuesta, 2)}")
        else:
            print(Fore.RED+"No ganaste")
            
#devueve el saldo actualizado
        print(Fore.GREEN+f"Saldo actual: {round(self.saldo, 2)}")
        input(Fore.RED+'Pulsa enter para continuar...')
        os.system('cls')
        return self.saldo




def menu_ruleta():
    saldo = float(input("Ingresa tu saldo inicial: "))
    juego = Ruleta(saldo)

#bucle del menu 
    while True:
        print("\n--- Menú ---")
        print("1. Apostar a número(s)")
        print("2. Apostar a color (rojo/negro)")
        print("3. Apostar a par/impar")
        print("4. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == '4':
            break

        try:
            #pide apuestas 
            apuesta = float(input("Cantidad a apostar: "))
            if apuesta <= 0:
                print(Fore.RED+"Apuesta inválida.")
                continue

            if opcion == '1':
                nums = input("Ingresa número(s) separados por coma (0-36 o 00): ")
                eleccion = [n.strip() for n in nums.split(',') if n.strip() in juego.numeros_ruleta]
                if not eleccion:
                    print(Fore.RED+"Números no válidos.")
                    continue
                eleccion = eleccion if len(eleccion) > 1 else eleccion[0]
                juego.jugar(apuesta, 'numero', eleccion)

            elif opcion == '2':
                #apuesat a color 
                color = input("Elige color (rojo/negro): ").strip().lower()
                if color not in ['rojo', 'negro']:
                    print("❌ Color no válido.")
                    continue
                juego.jugar(apuesta, 'color', color)

            elif opcion == '3':
                #apuesta de par e imapr 
                paridad = input("Elige (par/impar): ").strip().lower()
                if paridad not in ['par', 'impar']:
                    print(Fore.RED+"Opción no válida.")
                    continue
                juego.jugar(apuesta, 'par_impar', paridad)

        except:
            print(Fore.RED+"Entrada inválida. Intenta de nuevo.")

    print(Fore.GREEN+f"\nGracias por jugar. Saldo final: {juego.saldo}")







