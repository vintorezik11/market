import json
import pprint
flag_add = bool
flag_del = bool
bacet = {}
balanceez_bez = 0

warehouse = {}
basket = {}

customer_balance = 0

a = 0

def get_data_basket():
    global basket
    with open("basket.json", "r", encoding="UTF-8") as file:
        basket = json.load(file)

def save_data_basket():
    global basket
    with open("basket.json", "w", encoding="UTF-8") as file:
        json.dump(basket, file, ensure_ascii=False, indent=4)

warehouse_pro = {}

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

def customer():
    while True:
        get_data_basket()
        print(f"Меню покупателя 🛍️\nВаш баланс = {customer_balance}₽ 💳\nКорзина: {basket} 🛒\n"
        f"Баланс корзины = {balanceez_bez}\n"
        f"Действия: Пополнить баланс - 1, Добавить товар в корзину - 2, Назад - 3, Оплатить баланс корзины - 4")
        k = input_number()
        if k == "3":
            break
        elif k == "1":
            balance()
        elif k =="2":
            buy()
        elif k == "4":
            oplata_korz()

def oplata_korz():
    global balanceez_bez
    global basket
    global customer_balance
    while True:
        print("Назад: назад. Вы зашли в меню оплаты баланса корзины.")
        print("Вы уверены? Да - 1 🤗 Нет - 2 🥺")
        answer = input("Введите ответ: ")
        if answer == "1":
            if balanceez_bez == 0:
                print("Сначала добавьте товар в корзину.")
                break
            elif customer_balance - balanceez_bez >= 0:
                customer_balance = customer_balance - balanceez_bez
                balanceez_bez = 0
                basket = {}
                save_data_basket()
                print("Оплата прошла успешно. 💳✅ Приходите к нам еще! 😉 ")
                break
            else:
                print("Почтии! Пополните баланс и вернитесь сюда!")
                break
        elif answer == "2":
            print("Надеемся, что вы пошли пополнять баланс!😉")
            break
        else:
            print("Будьте внимательнее❗")

def buy():
    global balanceez_bez
    get_data()
    categories = []
    marks = []
    models = []
    while True:
        for category_now in warehouse:
            categories.append(category_now)
        print(f"Назад(Меню): назад. Какую категорию товаров вы хотите выбрать?")
        print(*categories)
        categories.clear()
        category = input("Ввод: ").capitalize()
        if category == "Назад":
            break
        elif warehouse.get(category) != None:
            while True:
                print("Назад: назад. Вернуться в меню - 3. Какую марку вы хотите выбрать?")
                for marka_now in warehouse[category]:
                        marks.append(marka_now)
                print(*marks)
                marks.clear()
                marka = input("Ввод: ").capitalize()
                if marka == "3":
                    return
                elif marka == "Назад":
                    break
                elif warehouse[category].get(marka) != None:
                    while True:
                        print("Назад: назад. Закончить покупку - 3. Какую модель вы хотите выбрать?")
                        for model_now in warehouse[category][marka]:
                            if warehouse[category][marka][model_now]["Количество"] != 0:
                                models.append(model_now)
                        print(*models)
                        models.clear()
                        model = input("Ввод: ").capitalize()
                        if model == "3":
                            return
                        elif model == "Назад":
                            break
                        elif warehouse[category][marka].get(model) != None:
                            while True:
                                print(f"Вы точно хотите купить {model}? Y/N")
                                agreement = input("Ввод: ").capitalize()
                                if agreement == "Да":
                                    while True:
                                        print(f"Отлично, хороший выбор! Вернуться в меню - меню\n"
                                              f"Количество данных моделей = {warehouse[category][marka][model]["Количество"]}\n"
                                              f"Введите количество, cколько вам нужно и не больше!")
                                        kolvo = input("Ввод: ").lower()
                                        if kolvo == "меню":
                                            return
                                        elif warehouse[category][marka][model]["Количество"] - int(kolvo) >= 0:
                                            while True:
                                                print(f"Вы точно хотите купить {model} c количеством {kolvo}? Y/N")
                                                agreement = input("Ввод: ").capitalize()
                                                if agreement == "Да":
                                                    get_data()
                                                    warehouse[category][marka][model]["Количество"] = warehouse[category][marka][model]["Количество"] - int(kolvo)
                                                    save_data()
                                                    get_data_basket()
                                                    if basket.get(model) != None:
                                                        basket[model] = int(kolvo) + basket[model]
                                                        save_data_basket()
                                                        balanceez_bez += int(kolvo) * warehouse[category][marka][model]["Цена"]
                                                        return
                                                    else:
                                                        basket[model] = int(kolvo)
                                                        save_data_basket()
                                                        balanceez_bez += int(kolvo) * warehouse[category][marka][model]["Цена"]
                                                        return
                                                elif agreement == "Нет":
                                                    break
                                                else:
                                                    print("Да или нет?")
                                        else:
                                            print("Невозможно❗")
                                elif agreement == "Нет":
                                    break
                                else:
                                    print("Да или нет?")
                        else:
                            print("Такая модель отсутствует❗")
                else:
                    print("Такая марка отсутствует❗")
        else:
            print("Такая категория отсутствует❗")


def balance():
    global customer_balance
    while True:
        summa = input("Хотите назад??😡 Введите назад. Помните, что никому нельзя говорить код! Ввод: ").lower()
        if summa.isdigit():
            summa = int(summa)
            customer_balance = customer_balance + summa
            print("Успешно! ✅")
            break
        elif summa == "назад":
            break
        else:
            print("Будьте внимательнее❗")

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
        elif num == "1":
            customer()

main()