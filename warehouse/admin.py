import json
import pprint
flag_add = bool
flag_del = bool

warehouse_pro = {}

warehouse = {}

def save_data():
    global warehouse
    with open("warehouse.json", "w", encoding="UTF-8") as file:
        json.dump(warehouse, file, ensure_ascii=False, indent=4)

def get_data():
    global warehouse
    with open("warehouse.json", "r", encoding = "UTF-8") as file:
        warehouse = json.load(file)

def input_number():
    while True:
        a = input("Выберите действие: ")
        if a.isdigit() == True:
            return a
        else:
            print("Будьте внимательней❗")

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

def admin():
    while True:
        print(f"Меню админа 👩‍💻\n"
            f"Действия: Вывод текущего словаря - 0. Добавление товара - 1, Удаление товара - 2, Выйти из меню админа - 3.")
        action = input_number()
        if action == "3":
            break
        elif action == "0":
            get_data()
            pprint.pprint(warehouse)
        elif action == "1":
            add()
        elif action == "2":
            delete()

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

def add():
    global flag_add
    while True:
        if flag_add == False:
            flag_add = True
            return
        print("Назад(Меню) - 4. Добавить товар(ы) - 1. Добавить марку(и) - 2. Добавить категорию(и) - 3")
        action = input_number()
        if action == "4":
            return
        elif action == "1":
            action1_add()
        elif action == "2":
            action2_add()
        elif action == "3":
            action3_add()

def action1_add():
    price_quantity = []
    global flag_add
    global warehouse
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
            flag_add = False
            return
        elif warehouse.get(category) != None:
            while True:
                print("Назад - 4. Меню - 5. Какую марку вы хотите выбрать?")
                for mark_now in warehouse[category]:
                    marks.append(mark_now)
                print(*marks)
                marks.clear()
                marka = input("Ввод: ").capitalize()
                if marka == "4":
                    break
                elif marka == "5":
                    flag_add = False
                    return
                elif warehouse[category].get(marka) != None:
                    while True:
                        print("Назад - 4. Закончить - 5. Какой товар вы хотите добавить?")
                        model = input("Ввод: ")
                        if model == "4":
                            break
                        elif model == "5":
                            flag_add = False
                            return
                        else:
                            print(f"Вы уверены что хотите добавить товар {model}? Y/N")
                            agreement_model = input("Ввод: ").capitalize()
                            if agreement_model == "Да":
                                while True:
                                    print("Отлично! Теперь введите цену и кол-во.")
                                    price_quantity.append(input("Цена: "))
                                    price_quantity.append(input("Количество: "))
                                    print(f"Вы уверены что хотите добавить товар {model}\nЦена = {price_quantity[0]},"
                                        f"Количество = {price_quantity[1]}?  Y/N")
                                    agreement = input("Ввод: ").capitalize()
                                    if agreement == "Да":
                                        get_data()
                                        warehouse[category][marka][model] = {"Цена": price_quantity[0],
                                                                            "Количество": price_quantity[1]}
                                        save_data()
                                        print("Успешно ✅")
                                        break
                                    elif agreement == "Нет":
                                        price_quantity.clear()
                                        continue
                            elif agreement_model == "Нет":
                                del model
                                continue
                else:
                    print("Такая марка отсутствует❗")
        else:
            print("Такая категория отсутствует❗")

def action2_add():
    global flag_add
    catigories = []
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
            flag_add = False
            return
        elif warehouse.get(category) != None:
            while True:
                print("Назад - 4. Закончить - 5. Какую марку вы хотите добавить?")
                marka = input("Ввод: ").capitalize()
                if marka == "4":
                    break
                elif marka == "5":
                    flag_add = False
                    return
                else:
                    while True:
                        print(f"Вы уверены что хотите добавить марку {marka}? Y/N")
                        agreement = input("Ввод: ").capitalize()
                        if agreement == "Нет":
                            break
                        elif agreement == "Да":
                            get_data()
                            warehouse[category] = {marka: {}}
                            save_data()
                            print("Успешно ✅")
                            break
        else:
            print("Такая категория отсутствует❗")

def action3_add():
    global flag_add
    while True:
        print("Назад - 4. Закончить - 5. Какую категорию вы хотите добавить?")
        category = input("Ввод: ").capitalize()
        if category == "4":
            break
        elif category == "5":
            flag_add = False
            break
        else:
            while True:
                print(f"Вы уверены что хотите добавить категорию {category}? Y/N")
                agreement = input("Ввод: ").capitalize()
                if agreement == "Нет":
                    break
                elif agreement == "Да":
                    get_data()
                    warehouse[category] = {}
                    save_data()
                    print("Успешно ✅")
                    break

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






