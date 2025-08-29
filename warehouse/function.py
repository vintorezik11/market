import json
def input_number():
    while True:
        a = input("Выберите действие: ")
        if a.isdigit() == True:
            return a
        else:
            print("Будьте внимательней!")

def save_data():
    global warehouse
    with open("warehouse.json", "w", encoding="UTF-8") as file:
        json.dump(warehouse, file, ensure_ascii=False, indent=4)

def get_data():
    global warehouse
    with open("warehouse.json", "r", encoding = "UTF-8") as file:
        warehouse = json.load(file)