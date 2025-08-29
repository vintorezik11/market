flag_del = bool
import json
import pprint
warehouse = {}

def get_data():
    global warehouse
    with open("warehouse.json", "r", encoding = "UTF-8") as file:
        warehouse = json.load(file)

def save_data():
    global warehouse
    with open("warehouse.json", "w", encoding="UTF-8") as file:
        json.dump(warehouse, file, ensure_ascii=False, indent=4)

def input_number():
    while True:
        a = input("Выберите действие: ")
        if a.isdigit() == True:
            return a
        else:
            print("Будьте внимательней❗")

def admin():
    while True:
        print(f"Меню админа 👩‍💻\n"
            f"Действия: Вывод текущего словаря - 0. Добавление товара - 1, Удаление товара - 2, Выйти из меню админа - 3.")
        action = input_number()
        if action == "3":
            break
        elif action == "2":
            delete()
        elif action == "0":
            get_data()
            pprint.pprint(warehouse)

def delete():
    global flag_del
    while True:
        if flag_del == False:
            flag_del = True
            return
        print("Назад(Меню) - 4. Удалить товар(ы) - 1. Удалить марку - 2. Удалить категорию - 3.")
        action = input_number()
        if action == "4":
            return
        elif action == "1":
            action1_del()
        elif action == "2":
            action2_del()
        elif action == "3":
            action3_del()

def action3_del():
    get_data()
    global flag_del
    catigories = []
    while True:
        print("Назад - 4. Закончить удаление - 5. Какую категорию вы хотите удалить?")
        for category_now in warehouse:
            catigories.append(category_now)
        print(*catigories)
        catigories.clear()
        category = input("Ввод: ").capitalize()
        if category == "4":
            break
        elif category == "5":
            flag_del = False
            return
        elif warehouse.get(category) != None:
            get_data()
            warehouse.pop(category)
            save_data()
            print("Удаление прошло успешно ✅")
        else:
            print("Такая категория отсутствует❗")

def action2_del():
    get_data()
    global flag_del
    catigories = []
    marks = []
    models = []
    while True:
        print("Назад - 4. Меню - 5. Какую категорию вы хотите выбрать?")
        for category_now in warehouse:
            catigories.append(category_now)
        print(*catigories)
        catigories.clear()
        category = input("Ввод: ").capitalize()
        if category == "4":
            break
        elif category == "5":
            flag_del = False
            return
        elif warehouse.get(category) != None:
            while True:
                print("Назад - 4. Закончить удаление - 5. Какую марку вы хотите удалить?")
                for marka_now in warehouse[category]:
                    marks.append(marka_now)
                print(*marks)
                marks.clear()
                marka = input("Ввод: ").capitalize()
                if marka == "4":
                    break
                elif marka == "5":
                    flag_del = False
                    return
                elif warehouse[category].get(marka) != None:
                    get_data()
                    warehouse[category].pop(marka)
                    save_data()
                    print("Удаление прошло успешно ✅")
                else:
                    print("Такая марка отсутствует❗")
        else:
            print("Такая категория отсутствует❗")

def action1_del():
    get_data()
    global flag_del
    catigories = []
    marks = []
    models = []
    while True:
        print("Назад - 4. Меню - 5. Какую категорию вы хотите выбрать?")
        for category_now in warehouse:
            catigories.append(category_now)
        print(*catigories)
        catigories.clear()
        category = input("Ввод: ").capitalize()
        if category == "4":
            break
        elif category == "5":
            flag_del = False
            return
        elif warehouse.get(category) != None:
            while True:
                print("Назад - 4. Меню - 5. Какую марку вы хотите выбрать?")
                for marka_now in warehouse[category]:
                    marks.append(marka_now)
                print(*marks)
                marks.clear()
                marka = input("Ввод: ").capitalize()
                if marka == "4":
                    break
                elif marka == "5":
                    flag_del = False
                    return
                elif warehouse[category].get(marka) != None:
                    while True:
                        print("Назад - 4. Закончить удаление - 5. Какой товар вы хотите удалить? ")
                        for model_now in warehouse[category][marka]:
                            models.append(model_now)
                        model = input("Ввод: ").capitalize()
                        if model == "4":
                            break
                        elif model == "5":
                            flag_del = False
                            return
                        elif warehouse[category][marka].get(model) != None:
                            get_data()
                            warehouse[category][marka].pop(model)
                            save_data()
                            print("Удаление прошло успешно ✅")
                        else:
                            print("Такого товара нету❗")
                else:
                    print("Такая марка отсутствует❗")
        else:
            print("Такая категория отсутствует❗")

def cezar_shifr():
    slovo_true = ""
    key = input("Введите ключ 🔑: ")
    key1 = key[::-1]
    slovo = list(map(int, input("Введите шифр: ").split()))
    for i in range(len(slovo)):
        slovo_true += key1[slovo[i] - 1]
    if slovo_true == "tehnoplus":
        print("Проверка личности прошла успешно ✅")
        return True

def main():
    while True:
        print("👋Здравствуйте! Вас приветствует магазин техники 🕿ТехноПлюс🕿\n""Продолжить как покупатель 👤🛍️ - 1\n"
            "Продолжить как администратор 👩‍💻🔑 - 2")
        num = input_number()
        if num == "2":
            if cezar_shifr() == True:
                while True:
                    admin()
                    break
            else:
                print("Вы не пошли проверку ❌")

main()