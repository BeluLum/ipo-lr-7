#Ермаченко Александра в5
import json
import sys


def menu():
    print("\nВывести все записи - 1")
    print("Вывести запись по полю - 2")
    print("Добавить запись - 3")
    print("Удалить запись по полю - 4")
    print("Выйти из программы - 5\n")

    action_selection = input()

    if not action_selection.isnumeric():
        print("Номер действия некорректен. Введите номер соответcтвенно меню")
        return menu()

    action_selection = int(action_selection)

    match action_selection:
        case 1:
            information()
        case 2:
            index_info()
        case 3:
            add_info()
        case 4:
            delete_info()
        case 5:
            exit()


def information():
    with open("sities.json", 'r', encoding="utf-8") as file:
        info = json.load(file)
        for i in info:
            if ((i["is_big"]) == True):
                size = "крупный"
            else:
                size = "небольшой"
            print(f'Айди города: {i["id"]} \n Название: {i["name"]} \n Страна: {i["country"]} \n Размер: {size} \n Население: {i["people_count"]} \n -----')
    menu()
              
def index_info():
    with open("sities.json", 'r', encoding="utf-8") as file:
        info = json.load(file)
        success_flag = False
        try:
            id_to_find = int(input("Введите айди искомого города: "))
        except:
            print("Айди введен некорректно.")
            menu()
            return
            
        for i in info:
            if ((i["is_big"]) == True):
                size = "крупный"
            else:
                size = "небольшой"
                        
            if((i["id"]) == id_to_find):
                print(f'Айди города: {i["id"]} \n Название: {i["name"]} \n Страна: {i["country"]} \n Размер: {size} \n Население: {i["people_count"]} \n -----')
                success_flag = True  
                break

        if not success_flag:
            print("Не найдено\n")
    menu()
        
def add_info():
    with open("sities.json", 'r', encoding="utf-8") as file:
        info = json.load(file)  
    
    try:
        id = int(input("Введите айди: "))
    except:
        print("Айди введен некорректно.")
        menu()
        return
    
    name = input("Введите название города: ")
    country = input("Введите страну: ")
    
    if name.isdigit() or country.isdigit():
        print("Название города или страны введено некорректно")
        menu()
        return
    
    try:
        people_count = int(input("Введите численность населения: "))
    except:  
        print("Численность населения введена некорректно.")
        menu()
        return
    
    if (people_count > 100000):
        is_big = True
    else:
        is_big = False
    
    city = {"id": id, "name": name, "country": country, "people_count": people_count, "is_big": is_big}
    info.append(city)
    
    with open("sities.json", 'w', encoding="utf-8") as file:
        json.dump(info, file, ensure_ascii=False, indent=4)
    
    menu()
       
def delete_info():
    with open("sities.json", 'r', encoding="utf-8") as file:
        info = json.load(file) 
    
    success_flag = False
    try:
        id_to_find = int(input("Введите айди города для удаления: "))
    except:
        print("Айди введен некорректно.")
        menu()
        return
    
    for i in info:
        if((i["id"]) == id_to_find):
            info.remove(i)
            success_flag = True
            break
    
    if not success_flag:
        print("Не найдено\n")
    else:
        with open("sities.json", 'w', encoding="utf-8") as file:
            json.dump(info, file, ensure_ascii=False, indent=4)
    
    menu()
            
def exit():
    sys.exit()

menu()