#importaa el modulo random
import random
import os
from colorama import init, Fore, Back, Style
init(autoreset=True)

#creo la clase tragaperras
class Tragaperras:
    def __init__(self, saldo):
        #guardo el saldo del jugador 
        self.saldo = saldo
        #simbolos en rodillos 
        self.simbolos = ['🍒', '🔔', '🍋', '⭐', '7', 'A', 'K']
        #lo que pagan en cada simbolo 
        self.premios = {'🍒': 2, '🔔': 5, '🍋': 3, '⭐': 4, '7': 10, 'A': 6, 'K': 7}

#funcion que muestra los rodillos 
    def mostrar_rodillos(self, rodillos):
        print("\n")
        #para cada fila de rodillos
        for fila in rodillos:
            #los simbolos lso separo con |
            print(" | ".join(fila))
        print("\n")

    def jugar(self, apuesta):
        #resta la apuestta al saldo
        self.saldo -= apuesta
        #crea 3 rodillos con los simbolos aleatorios 
        rodillos = [[random.choice(self.simbolos) for _ in range(3)] for _ in range(3)]
        #los muestra
        self.mostrar_rodillos(rodillos)

        # Inciializa las ganancias
        ganancias = 0
        
        #condicionales para verificar cuales osn las lineas ganadoras 
        #fila del medio 
        if rodillos[1][0] == rodillos[1][1] == rodillos[1][2]:
            simbolo = rodillos[1][0]
            #calculo de ganancias 
            ganancias += apuesta * self.premios[simbolo]
            print(Fore.GREEN+f"¡Línea central! Ganaste {ganancias} créditos")


        # Diagonales
        if rodillos[0][0] == rodillos[1][1] == rodillos[2][2]:
            simbolo = rodillos[0][0]
            #calculo de ganancias 
            ganancias += apuesta * self.premios[simbolo]
            print(Fore.GREEN+f"¡Diagonal \\! Ganaste {apuesta * self.premios[simbolo]} créditos")


        if rodillos[0][2] == rodillos[1][1] == rodillos[2][0]:
            simbolo = rodillos[0][2]
            #calculo de ganancias
            ganancias += apuesta * self.premios[simbolo]
            print(Fore.GREEN+f"¡Diagonal /! Ganaste {apuesta * self.premios[simbolo]} créditos")

#añade las ganancias al saldo
        self.saldo += ganancias

        
        if ganancias == 0:
            print(Fore.RED+"No hay líneas ganadoras")



        #muestra el saldo y lo devuelve actualizaddo 
        print(Fore.GREEN+f"Saldo actual: {self.saldo}")
        input(Fore.RED+'Pulsa enter pra continuar...')
        os.system('cls')
        return self.saldo
        