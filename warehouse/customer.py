import json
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

def get_data():
    global warehouse
    with open("warehouse.json", "r", encoding="UTF-8") as file:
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
            print("Будьте внимательнее❗")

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

while True:
    print("👋Здравствуйте! Вас приветствует магазин техники 🕿ТехноПлюс🕿\n""Продолжить как покупатель 👤🛍️ - 1\n"
          "Продолжить как администратор 👩‍💻🔑 - 2")
    num = input_number()
    if num == "1":
        customer()
