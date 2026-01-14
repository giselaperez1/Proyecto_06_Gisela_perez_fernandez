#importo los modulos
from tragaperras import Tragaperras
from ruleta import Ruleta
from blackjack import Blackjack
import os
from colorama import init, Fore, Back, Style
init(autoreset=True)

#creo la clase saldo
class Saldo:
    #saldo inicial de 100
    def __init__(self, inicial=100):
        #guardo el salgo del jugador
        self.saldo = inicial

#metodo para añadir saldo
    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(Fore.GREEN+f"Depositado: {cantidad}. Saldo actual: {self.saldo}")
        else:
            print(Fore.RED+"Cantidad inválida")

#funcion para el menu principal 
def mostrar_menu():
    print(Fore.GREEN+"1. Jugar Tragaperras")
    print(Fore.GREEN+"2. Jugar Ruleta")
    print(Fore.GREEN+"3. Jugar Blackjack")
    print(Fore.GREEN+"4. Depositar créditos")
    print(Fore.GREEN+"5. Ver saldo")
    print(Fore.RED+"6. Salir")
    return input(Fore.YELLOW+"Elige una opción: ")

saldo = Saldo()

os.system('cls')
#portada
print(Fore.RED+"""
                                                                         
        ♠ ♣ ♥ ♦   WELCOME TO  C A S I N O   R O Y A L E   ♦ ♥ ♣ ♠
        =========================================================
               ___     ___     ___     ___     ___     ___
              | A |   | K |   | Q |   | J |   |10 |   | 9 |
              |♠♠♠|   |♥♥♥|   |♣♣♣|   |♦♦♦|   |♠♠♠|   |♥♥♥|
              |___|   |___|   |___|   |___|   |___|   |___|

      



""")

input(Fore.GREEN+'Pulsa enter para empezar a jugar...')
os.system('cls')



#bucle while del menu principal
while True:
#titulo menu
    print(Fore.GREEN+'''

███╗   ███╗███████╗███╗   ██╗██╗   ██╗    ██████╗ ██████╗ ██╗███╗   ██╗ ██████╗██╗██████╗  █████╗ ██╗     
████╗ ████║██╔════╝████╗  ██║██║   ██║    ██╔══██╗██╔══██╗██║████╗  ██║██╔════╝██║██╔══██╗██╔══██╗██║     
██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║    ██████╔╝██████╔╝██║██╔██╗ ██║██║     ██║██████╔╝███████║██║     
██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║    ██╔═══╝ ██╔══██╗██║██║╚██╗██║██║     ██║██╔═══╝ ██╔══██║██║     
██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝    ██║     ██║  ██║██║██║ ╚████║╚██████╗██║██║     ██║  ██║███████╗
╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝     ╚═╝     ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝     
''')
#fin del titulo menu
    opcion = mostrar_menu()

#opcion de la tragaperras
    if opcion == '1':
        try:
            
            os.system('cls')
            print(Fore.YELLOW+''' ________  _______    ______    ______    ______   _______   ________  _______   _______    ______    ______  
/        |/       \  /      \  /      \  /      \ /       \ /        |/       \ /       \  /      \  /      \ 
$$$$$$$$/ $$$$$$$  |/$$$$$$  |/$$$$$$  |/$$$$$$  |$$$$$$$  |$$$$$$$$/ $$$$$$$  |$$$$$$$  |/$$$$$$  |/$$$$$$  |
   $$ |   $$ |__$$ |$$ |__$$ |$$ | _$$/ $$ |__$$ |$$ |__$$ |$$ |__    $$ |__$$ |$$ |__$$ |$$ |__$$ |$$ \__$$/ 
   $$ |   $$    $$< $$    $$ |$$ |/    |$$    $$ |$$    $$/ $$    |   $$    $$< $$    $$< $$    $$ |$$      \ 
   $$ |   $$$$$$$  |$$$$$$$$ |$$ |$$$$ |$$$$$$$$ |$$$$$$$/  $$$$$/    $$$$$$$  |$$$$$$$  |$$$$$$$$ | $$$$$$  |
   $$ |   $$ |  $$ |$$ |  $$ |$$ \__$$ |$$ |  $$ |$$ |      $$ |_____ $$ |  $$ |$$ |  $$ |$$ |  $$ |/  \__$$ |
   $$ |   $$ |  $$ |$$ |  $$ |$$    $$/ $$ |  $$ |$$ |      $$       |$$ |  $$ |$$ |  $$ |$$ |  $$ |$$    $$/ 
   $$/    $$/   $$/ $$/   $$/  $$$$$$/  $$/   $$/ $$/       $$$$$$$$/ $$/   $$/ $$/   $$/ $$/   $$/  $$$$$$/   ''')
            print('')
            
            #pedimos la apuesta 
            apuesta = int(input(Fore.YELLOW+"Apuesta para Tragaperras (1-10): "))
            if 1 <= apuesta <= 10 and apuesta <= saldo.saldo:
                slot = Tragaperras(saldo.saldo)
                #al jugar actualiza el saldo
                saldo.saldo = slot.jugar(apuesta)
            else:
                print(Fore.RED+"Apuesta inválida o saldo insuficiente")
        except:
            print(Fore.RED+"Debes ingresar un número")
            input(Fore.RED+'Pulsa enter para continuar...')
            os.system('cls')

    elif opcion == '2':
        os.system('cls')
        print(Fore.RED+'''
 _______   __    __  __        ________  ________  ______  
/       \ /  |  /  |/  |      /        |/        |/      \ 
$$$$$$$  |$$ |  $$ |$$ |      $$$$$$$$/ $$$$$$$$//$$$$$$  |
$$ |__$$ |$$ |  $$ |$$ |      $$ |__       $$ |  $$ |__$$ |
$$    $$< $$ |  $$ |$$ |      $$    |      $$ |  $$    $$ |
$$$$$$$  |$$ |  $$ |$$ |      $$$$$/       $$ |  $$$$$$$$ |
$$ |  $$ |$$ \__$$ |$$ |_____ $$ |_____    $$ |  $$ |  $$ |
$$ |  $$ |$$    $$/ $$       |$$       |   $$ |  $$ |  $$ |
$$/   $$/  $$$$$$/  $$$$$$$$/ $$$$$$$$/    $$/   $$/   $$/ 
      ''')
        print('')
        print(Fore.YELLOW+"\nTipos de apuesta:")
        #apostar numero
        print(Fore.GREEN+"1. Número (paga 35x)")
        #apuesta de color 
        print(Fore.GREEN+"2. Color (rojo/negro, paga 2x)")
        #apuesta pra numeros pares e impares
        print(Fore.GREEN+"3. Par/impar (paga 2x)")
        tipo_opcion = input(Fore.YELLOW+"Elige tipo (1-3): ")
        
        if tipo_opcion in ['1', '2', '3']:
            try:
                os.system('cls')
                #pide la cantidad para la apuesta
                apuesta = int(input(Fore.YELLOW+"Apuesta(0-10) : "))
                #condicional para comprobar si el saldo es suficiente 
                if apuesta > saldo.saldo:
                    print(Fore.RED+"Saldo insuficiente")
                    continue
                    
                ruleta = Ruleta(saldo.saldo)
                #apuestas para numeros 
                if tipo_opcion == '1':
                    num = input("Elige número (0-36) : ")
                    saldo.saldo = ruleta.jugar(apuesta, 'numero', num)

                elif tipo_opcion == '2':
                    #apuestas de color
                    color = input(Fore.YELLOW+"Elige color (rojo/negro) : ")
                    saldo.saldo = ruleta.jugar(apuesta, 'color', color)
                else:
                    
                    #apuestas de par o impar 
                    paridad = input(Fore.YELLOW+"Elige (par/impar) : ")
                    saldo.saldo = ruleta.jugar(apuesta, 'paridad', paridad)
            except:
                print(Fore.RED+"Error en apuesta")
                input(Fore.RED+'Pulsa enter para continuar...')
                os.system('cls')

    elif opcion == '3':

        #juego de blackjack
        try:
            os.system('cls')
            print(Fore.CYAN+''' _______   __         ______    ______   __    __     _____   ______    ______   __    __ 
/       \ /  |       /      \  /      \ /  |  /  |   /     | /      \  /      \ /  |  /  |
$$$$$$$  |$$ |      /$$$$$$  |/$$$$$$  |$$ | /$$/    $$$$$ |/$$$$$$  |/$$$$$$  |$$ | /$$/ 
$$ |__$$ |$$ |      $$ |__$$ |$$ |  $$/ $$ |/$$/        $$ |$$ |__$$ |$$ |  $$/ $$ |/$$/  
$$    $$< $$ |      $$    $$ |$$ |      $$  $$<    __   $$ |$$    $$ |$$ |      $$  $$<   
$$$$$$$  |$$ |      $$$$$$$$ |$$ |   __ $$$$$  \  /  |  $$ |$$$$$$$$ |$$ |   __ $$$$$  \  
$$ |__$$ |$$ |_____ $$ |  $$ |$$ \__/  |$$ |$$  \ $$ \__$$ |$$ |  $$ |$$ \__/  |$$ |$$  \ 
$$    $$/ $$       |$$ |  $$ |$$    $$/ $$ | $$  |$$    $$/ $$ |  $$ |$$    $$/ $$ | $$  |
$$$$$$$/  $$$$$$$$/ $$/   $$/  $$$$$$/  $$/   $$/  $$$$$$/  $$/   $$/  $$$$$$/  $$/   $$/ ''')
            print('')
            #pide la cantidad a apostar 
            apuesta = int(input(Fore.YELLOW+"Apuesta para Blackjack(0-10) : "))
            #comprueba si hay saldo disponible
            if apuesta <= saldo.saldo:
                blackjack = Blackjack(saldo.saldo)
                #al jugar actualizamos el saldo
                saldo.saldo = blackjack.jugar(apuesta)
            else:
                print(Fore.RED+"Saldo insuficiente")
                input(Fore.RED+'Pulsa enter para continuar...')
                os.system('cls')
        except:
            print(Fore.RED+"Apuesta inválida")
            input(Fore.RED+'Pulsa enter para continuar...')
            os.system('cls')


    elif opcion == '4':
        #opcion para meter creditos 
        try:
            os.system('cls')
            print(Fore.GREEN+'''  ______   _______   ________  _______   ______  ________   ______    ______  
 /      \ /       \ /        |/       \ /      |/        | /      \  /      \ 
/$$$$$$  |$$$$$$$  |$$$$$$$$/ $$$$$$$  |$$$$$$/ $$$$$$$$/ /$$$$$$  |/$$$$$$  |
$$ |  $$/ $$ |__$$ |$$ |__    $$ |  $$ |  $$ |     $$ |   $$ |  $$ |$$ \__$$/ 
$$ |      $$    $$< $$    |   $$ |  $$ |  $$ |     $$ |   $$ |  $$ |$$      \ 
$$ |   __ $$$$$$$  |$$$$$/    $$ |  $$ |  $$ |     $$ |   $$ |  $$ | $$$$$$  |
$$ \__/  |$$ |  $$ |$$ |_____ $$ |__$$ | _$$ |_    $$ |   $$ \__$$ |/  \__$$ |
$$    $$/ $$ |  $$ |$$       |$$    $$/ / $$   |   $$ |   $$    $$/ $$    $$/ 
 $$$$$$/  $$/   $$/ $$$$$$$$/ $$$$$$$/  $$$$$$/    $$/     $$$$$$/   $$$$$$/  ''')
            print('')
            cantidad = int(input(Fore.GREEN+"Créditos a depositar: "))
            #llamo al metodo depositar 
            saldo.depositar(cantidad)
            input(Fore.RED+'Pulsa enter para continuar...')
            os.system('cls')
        except:
            print(Fore.RED+"Cantidad inválida")
            input(Fore.RED+'Pulsa enter para continuar...')
            os.system('cls')

    elif opcion == '5':
        os.system('cls')
        print(Fore.GREEN+'''  ______    ______   __        _______    ______  
 /      \  /      \ /  |      /       \  /      \ 
/$$$$$$  |/$$$$$$  |$$ |      $$$$$$$  |/$$$$$$  |
$$ \__$$/ $$ |__$$ |$$ |      $$ |  $$ |$$ |  $$ |
$$      \ $$    $$ |$$ |      $$ |  $$ |$$ |  $$ |
 $$$$$$  |$$$$$$$$ |$$ |      $$ |  $$ |$$ |  $$ |
/  \__$$ |$$ |  $$ |$$ |_____ $$ |__$$ |$$ \__$$ |
$$    $$/ $$ |  $$ |$$       |$$    $$/ $$    $$/ 
 $$$$$$/  $$/   $$/ $$$$$$$$/ $$$$$$$/   $$$$$$/  ''')
        print('')
        #opcion par ver el saldo disponible 
        print(Fore.GREEN+f"\nSaldo actual: {saldo.saldo} créditos")
        input(Fore.RED+'Pulsa enter para continuar...')
        os.system('cls')

    elif opcion == '6':
        os.system('cls')
        print(Fore.RED+'''
           _ _                _             _      _                                                           
          | (_)              | |           | |    | |                                                          
 ___  __ _| |_  ___ _ __   __| | ___     __| | ___| |  _ __  _ __ ___   __ _ _ __ __ _ _ __ ___   __ _         
/ __|/ _` | | |/ _ | '_ \ / _` |/ _ \   / _` |/ _ | | | '_ \| '__/ _ \ / _` | '__/ _` | '_ ` _ \ / _` |        
\__ | (_| | | |  __| | | | (_| | (_) | | (_| |  __| | | |_) | | | (_) | (_| | | | (_| | | | | | | (_| |  _ _ _ 
|___/\__,_|_|_|\___|_| |_|\__,_|\___/   \__,_|\___|_| | .__/|_|  \___/ \__, |_|  \__,_|_| |_| |_|\__,_| (_(_(_)
                                                      | |               __/ |                                  
                                                      |_|              |___/                                   
''')
        print('')
        #opcion para salir 
        print(Fore.GREEN+"Gracias por jugar. ¡Vuelve pronto!")
        input(Fore.RED+'Pulsa enter para continuar...')
        os.system('cls')
        break
        

    else:
        print(Fore.RED+"Opción inválida")
        input(Fore.RED+'Pulsa enter para continuar...')
        os.system('cls')