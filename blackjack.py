#importo el modulo random
import random
import os
from colorama import init, Fore, Back, Style
init(autoreset=True)

#creo la clase blackjack
class Blackjack:
    def __init__(self, saldo):
        #guardo el aldo del jugador 
        self.saldo = saldo

    def valor_carta(self, carta):
        #condicionales para el calculo de valores de las cartas 
        if carta in ['J', 'Q', 'K']:
            return 10
        elif carta == 'A':
            return 11
        return int(carta)

    def calcular_puntos(self, mano):
        #calcula los puntos que hay en su mano 
        puntos = sum(self.valor_carta(c) for c in mano)
        #cuenta lso ases
        ases = mano.count('A')
        while puntos > 21 and ases > 0:
            puntos -= 10
            ases -= 1
        return puntos

    def jugar(self, apuesta):
        #resta la apueta al saldo
        self.saldo -= apuesta
        #creamos la baraja aleatoriamnete 
        baraja = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'] * 4
        random.shuffle(baraja)
    #LE da  2 cartas  al jugador y otras 2 al crupier 
        jugador = [baraja.pop(), baraja.pop()]
        crupier = [baraja.pop(), baraja.pop()]

        #muetsra las cartas del jugador 
        print(Fore.MAGENTA+f"\nTus cartas: {jugador} ({self.calcular_puntos(jugador)})") #muestra una carta del crupier 
        print(Fore.CYAN+f"Crupier muestra: {crupier[0]} y ??")

#bucle while 
        while self.calcular_puntos(jugador) < 21:
            opcion = input(Fore.YELLOW+"¿pedir o plantarse ? ").lower()
            #condiconal para saber si pide carta  o no
            if opcion == 'pedir':
                #añade carta 
                jugador.append(baraja.pop())
                print(Fore.MAGENTA+f"Tus cartas: {jugador} ({self.calcular_puntos(jugador)})")
            else:
                break
        #bucle while en el turno del crupier  pide carta si tiene menos de 17
        while self.calcular_puntos(crupier) < 17:
            crupier.append(baraja.pop())

        #muestra resultados
        print(Fore.MAGENTA+f"\nTus cartas finales: {jugador} ({self.calcular_puntos(jugador)})")
        print(Fore.CYAN+f"Cartas del crupier: {crupier} ({self.calcular_puntos(crupier)})")

        #puntos de cada uno
        puntos_j = self.calcular_puntos(jugador)
        puntos_c = self.calcular_puntos(crupier)
        #condicionales para saber si el jugador se pasa y pierde o le gana 
        if puntos_j > 21:
            print(Fore.RED+"Te pasaste. Pierdes.")

        elif puntos_c > 21 or puntos_j > puntos_c:
            ganancia = apuesta * 2
            self.saldo += ganancia
            print(Fore.GREEN+f"¡Ganaste {ganancia} créditos!")

        elif puntos_j == puntos_c:
            self.saldo += apuesta
            print(Fore.YELLOW+"Empate. Recuperas tu apuesta.")

        else:
            print(Fore.GREEN+"Gana el crupier. Pierdes.")

            
        #muestra saldo final 
        print(Fore.GREEN+f"Saldo actual: {self.saldo}")
        input(Fore.GREEN+'Pulsa enter para continuar...')
        os.system('cls')
        return self.saldo