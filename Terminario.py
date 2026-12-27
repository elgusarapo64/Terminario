import msvcrt
import random
from pynput import keyboard
from pathlib import Path
import keyboard as bb
import time
import os
import json
from game_data import items, check_dataplayerjson
dataplayer = check_dataplayerjson()
position = 0
max_posit = 0
enter_was_pressed = False
esc_was_pressed = False 
e_was_pressed = False 

def get_data(namedatafile):
    with open(namedatafile, "r") as file:
        namedata = (json.load(file))
    return namedata

def save_data(namedatafile, savedata):
    with open(namedatafile, "w") as file:
        json.dump(savedata, file)
    return

def loadgame():
    while True:
        print("\x1b[10A\r\x1b[J", end="")
        while msvcrt.kbhit():
            msvcrt.getch()
        time.sleep(0.2)
        DP_file = input("enter the name of the game you want to load (or enter \"exit\" to quit):\n")
        if DP_file.lower() == "exit":
            return
        
        try: 
            DP_file = Path("./saved_games_f/" + DP_file)
            if str(DP_file)[-5:] != ".json":
                DP_file = Path(str(DP_file) + ".json")
            dataplayer = get_data(namedatafile=DP_file)
            return dataplayer
        
        except FileNotFoundError:
            print("\x1b[10A\r\x1b[J", end="")
            print("Save data not found, please, try again...")
            time.sleep(2)
            

def savegame(dataplayer):
    print("\x1b[10A\r\x1b[J", end="")
    while msvcrt.kbhit():
        msvcrt.getch()
    
    time.sleep(0.2)
    DP_file = input("enter a name for this game please (or enter \"exit\" to quit):\n")
    if DP_file.lower() == "exit":
        return 
    DP_file = Path("./saved_games_f/" + DP_file)
    if str(DP_file)[-5:] != ".json":
        DP_file = Path(str(DP_file) + ".json")

    save_data(namedatafile=DP_file,savedata=dataplayer)
    return

# ! funciones que no importan mucho
# * ---------------------------------------------------------------------------------------
def reprice(weapon_stats, potion_effects):
    #aqui falta la logica de como los tienderos van a cambiar el precio de las armas
    #segun las tiendas
    return
    
def accept():
    global enter_was_pressed

    while True:
        listener()
        
        if enter_was_pressed:
            enter_was_pressed = False
            return    
        
# * ----------------------------------------------------------------------------------------

def listener():
    listener = keyboard.Listener(
        on_press=menu_wrapping_and_selection
    )
    listener.start()
    listener.join()
    
def menu_wrapping_and_selection(key):
    global position
    global enter_was_pressed
    global esc_was_pressed
    global e_was_pressed
    global max_posit

    if key == keyboard.Key.right:
        if position == max_posit:
            position = 0
        else:
            position += 1
    elif key == keyboard.Key.left:
        if position == 0:
            position = max_posit
        else:
            position -= 1
    
    elif key == keyboard.Key.enter:
        while msvcrt.kbhit():
            msvcrt.getch()
        enter_was_pressed = True
        return False

    elif key == keyboard.Key.esc:
        while msvcrt.kbhit():
            msvcrt.getch()
        esc_was_pressed = True 
        return False 

    elif key == keyboard.KeyCode.from_char("e") or key == keyboard.KeyCode.from_char("E"):
        while msvcrt.kbhit():
            msvcrt.getch()
        e_was_pressed = True
        return False
    
    return False 
 
def description_of_items(item, items):
    print("\x1b[10A\r\x1b[J", end="")
    
    if item in items["weapon_stats"]["long_range"]:
        diccionary = items["weapon_stats"]
        category2 = "damage"
        category3 = "pasive_damage"
        category = "long_range"
        effect = "Pasive damage"

    elif item in items["weapon_stats"]["low_range"]:
        diccionary = items["weapon_stats"]
        category2 = "damage"
        category3 = "pasive_damage"
        category = "low_range"
        effect = "Pasive damage"
        
    else:
        if item in items["potion_effects"]["health potions"]:
            diccionary = items["potion_effects"]
            category = "health potions"
            category2 = "effects"
            category3 = "health_boost"
            effect = "Health boost"
                                 
    print(f"{effect}: {diccionary[category][item][category2][category3]}" \
          f"\nSkill N1: {diccionary[category][item][category2]["skill1"]}" \
          f"\nSkill N2: {diccionary[category][item][category2]["skill2"]}" \
          f"\nSkill N3: {diccionary[category][item][category2]["skill3"]}" \
          "\n*Ok")

    accept()
    return

# todo def world(dataplayer,weapon_stats):

    # ? falta desarrollo

def main_store(dataplayer, items):
    global enter_was_pressed
    global esc_was_pressed
    global e_was_pressed
    global position 
    global max_posit 

    commodity = [
    "Baby staff",
    "Spoon",
    "Killdragons sword",
    "Leaf",
    "Small healing potion",
    "Little pencil"
    ]

    while True:

        max_posit = len(commodity) - 1
        position = 0

        brand0 = "*"
        brand1 = ""
        brand2 = ""
        brand3 = ""
        brand4 = ""
        brand5 = ""
        brand6 = ""
        brands = [brand0,brand1,brand2,brand3,brand4,brand5,brand6]

        time.sleep(0.1)
        
        while len(brands) > 2:

            for index, brand in enumerate(brands):
                brands[index] = ""
                if index == position:
                    m_ind = index
            brands[m_ind] = "*"

            print("\x1b[10A\r\x1b[J", end="")
            print(f"hello {dataplayer["name"]} this is the store")
            print( "¡¡¡please, choose your purchase!!!, or else press Esc for go to the main menu...\n" \
                  f"{brands[0]}[{commodity[0]}]  {brands[1]}[{commodity[1]}]  {brands[2]}[{commodity[2]}]\n" \
                  f"{brands[3]}[{commodity[3]}]  {brands[4]}[{commodity[4]}]  {brands[5]}[{commodity[5]}]")     

            listener()

            if esc_was_pressed:
                esc_was_pressed = False 
                return 

            elif e_was_pressed:
               e_was_pressed = False 
               description_of_items(commodity[position],items)
               time.sleep(0.1)

            elif enter_was_pressed:
                enter_was_pressed = False
                # ! guardare el valor de la variable position usada para ubicar el elemento de la tienda que se eligio 
                # ! para comprar en una variable llamada selected, y que asi el cambio en la variable position no
                # ! afecte la compra
                selected = position 
                position = 0 


# * resumen para yo del futuro: decidi que el precio de las armas iba a ser un valor estatico en todas las tiendas
# * del mardito juego y que las tiendas le iban a subir o bajar porcentualmente el precio base a las marditas cosas, tambien 
# * que todas las armas y pociones de el juego iban a estar en items
#--------------------------------------------------------------------------------------------------------------------------------
                if commodity[selected] in items["weapon_stats"]["long_range"]:
                    price = items["weapon_stats"]["long_range"][commodity[selected]]["attributes"]["price"]
                elif commodity[selected] in items["weapon_stats"]["low_range"]:
                    price = items["weapon_stats"]["low_range"][commodity[selected]]["attributes"]["price"]
                elif commodity[selected] in items["potion_effects"]["health potions"]:
                    price = items["potion_effects"]["health potions"][commodity[selected]]["attributes"]["price"]
#--------------------------------------------------------------------------------------------------------------------------------
                time.sleep(0.2)
                brand0 = "*"
                brand1 = ""
                brands = [brand0, brand1]
                max_posit = 1

                while True:

                    for index, brand in enumerate(brands):
                        brands[index] = ""
                        if index == position:
                            m_ind = index
                    brands[m_ind] = "*"

                    print("\x1b[10A\r\x1b[J", end="")
                    print(f"its price is {price} rublons, do you really want buy {commodity[selected]}?         rublons:{dataplayer["rublons"]}" 
                        "\n(press \"E\" to see the attributes)\n" \
                        f"{brands[0]}yes  {brands[1]}no") 
                    time.sleep(0.2)           

                    listener()

                    if e_was_pressed:
                        e_was_pressed = False
                        description_of_items(commodity[selected],items)
                        time.sleep(0.1)

                    elif enter_was_pressed and position == 0:
                        enter_was_pressed = False

                        print("\x1b[10A\r\x1b[J", end="")
                        time.sleep(0.2)
                        if dataplayer["rublons"] >= price: 
                            dataplayer["rublons"] -= price

                            if commodity[selected] in items["weapon_stats"]["long_range"] or commodity[selected] in items["weapon_stats"]["low_range"]:
                                dataplayer["weapons"].append(commodity[selected])
                            else:
                                dataplayer["potions"].append(commodity[selected])

                            print("x1b[10A\r\x1b[J", end="")
                            print("your item has been purchase✅​\n*ok")
                            accept() 
                        else:
                            print("x1b[10A\r\x1b[J", end="")
                            print("you dont have enough rublons for buy this item, you are an egg mother\n*ok ")
                            accept()

                    elif enter_was_pressed and position == 1:
                        enter_was_pressed = False 
                        break
                        
def start(dataplayer,items):
    global position
    global enter_was_pressed
    global max_posit
    max_posit = 3
    position = 0 

    os.system("clear")
    brand1 = "*"
    brand2 = ""    
    brand3 = ""
    brand4 = ""
    brands = [brand1,brand2,brand3,brand4]

    while True:      
        
        for index, brand in enumerate(brands):
            brands[index] = ""
            if index == position:
                m_ind = index
        brands[m_ind] = "*"

        print("\x1b[10A\r\x1b[J", end="")
        print(f"this is the main menu, you can go to the store, play the game, save your game or load your games!!"\
              f"\n{brands[0]}[store]  {brands[1]}[play]  {brands[2]}[save]  {brands[3]}[load]") 
        
        listener()

        time.sleep(0.01)
        if enter_was_pressed and position == 0:
            enter_was_pressed = False
            position = 0
            main_store(dataplayer=dataplayer, items=items)

#---------------------------------------------------------------------------------------------------------------
        # * esto es un parche para que al ser presionada la opcion player que no esta programada aun, la variable 
        # * de estado enter_was_pressed no se quede activada por no cumplirse ninguna condicional que la 
        # *  haga falsa. el que borre esto es marico 

        if enter_was_pressed and position == 1:
            enter_was_pressed = False
            # ? aqui falta la funcion que ejecute el juego principal
 #---------------------------------------------------------------------------------------------------------------   
     
        elif enter_was_pressed and position == 2:
            enter_was_pressed = False
            position = 0
            savegame(dataplayer=dataplayer)

        elif enter_was_pressed and position == 3:
            enter_was_pressed = False
            position = 0
            loadgame()

start(dataplayer=dataplayer, items=items)

# * nota: el codigo no se entiende una vrga, arreglar eso 


               