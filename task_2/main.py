import json
import sys
result = False
code = str(input("введите код квалификации: "))
with open("dump.json", "r", encoding="utf-8") as file:
    info = json.load(file)  
    for i in info:
        if(i["model"]) == "data.specialty":
            if code == (i["fields"]["code"]):
                print(f" найдено ;) \n {code} >> Квалификация {i["fields"]["title"] , i["fields"]["c_type"]} \n")
                result = True
                    
print("не найдено :( ") if result != True else sys.exit