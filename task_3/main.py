#Ермаченко Александра В5
import json
import sys
operations_counter = 0
action_selection = 0
ptint("start code...")

with open("sities.json", 'r+', encoding="utf-8") as file:
    info = json.load(file)
    while(action_selection != 5):
        match action_selection:
            case 0:
                print("\nВывести все записи - 1")
                print("Вывести запись по полю - 2")
                print("Добавить запись - 3")
                print("Удалить запись по полю - 4")
                print("Выйти из программы - 5\n")
                action_selection = int(input())
            case 1:
                for i in info:
                    if ((i["is_big"]) == True):
                        size = "крупный"
                    else:
                        size = "небольшой"
                    print(f"Айди города: {i["id"]} \n Название: {i["name"]} \n Страна: {i["country"]} \n Размер: {size} \n Население: {i["people_count"]} \n -----")
                action_selection = 0
            case 2:
                success_flag = False
                id_to_find = int(input("Введите айди искомого города: "))
                for i in info:
                    if ((i["is_big"]) == True):
                        size = "крупный"
                    else:
                        size = "небольшой"
                        
                    if((i["id"]) == id_to_find):
                        print(f"Айди города: {i["id"]} \n Название: {i["name"]} \n Страна: {i["country"]} \n Размер: {size} \n Население: {i["people_count"]} \n -----")
                        success_flag = True  
                if (success_flag != True):
                    print("Нe найдено\n")   
                action_selection = 0
            case 3:
                with open("sities.json", 'w', encoding="utf-8") as file:
                    id = int(input("Введите айди: "))
                    name = str(input("Введите название города: "))
                    country = str(input("Введите страну : "))
                    people_count = int(input("Введите численность населения: "))
                    if (people_count > 100000):
                        is_big = True
                    else:
                        is_big = False
                    city = {"id": id, "name": name, "country": country, "people_count": people_count, "city size": is_big}
                    info.append(city)
                    json.dump(info, file, ensure_ascii=False, indent=4)
                    action_selection = 0
                    operations_counter += 1
            case 4:
                with open("sities.json", 'w', encoding="utf-8") as file:
                    success_flag = False
                    id_to_find = int(input("Введите айди искомого города для удаления: "))
                    for i in info:
                        if((i["id"]) == id_to_find):
                            info.remove(i)
                            json.dump(info, file, ensure_ascii=False, indent=4)
                            success_flag = True
                    if (success_flag != True):
                        print("Нe найдено\n")
                    action_selection = 0
                    operations_counter += 1
print(f"Колличество проведенных операций: {operations_counter}")
ptint("end code...")
sys.exit()







