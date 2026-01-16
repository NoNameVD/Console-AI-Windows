from AI_requests import request_search, BOTS

state = 0
bot_id = 0

while True:
    match state:
        case 0:
            print("Привет, это консольное приложение для использования AI ассистентов")
            print("Введите слово '!Стоп' для остановки. (Всем пофиг все на крестик закрывают)")
            state = 1
        case 1:
            gen_assistant = " ".join(f"{num}. {BOTS[num]['name']}" for num in BOTS)
            print("\nВыбери AI ассистента: " + gen_assistant)
            bot_id = input("Введите номер ассистента: ")
            if bot_id in [str(num) for num in BOTS]:
                    bot_id = int(bot_id)
                    print(f"Бот под номером {bot_id} успешно выбран. Если хотите выбрать другого введите '!Меню'\n")
                    state = 2
            else:
                print("!!Введено некорректное значение!!")
        case 2:
            request_user = input("Вводите свой вопрос: ")
            match request_user:
                case "!Стоп":
                    break
                case "!Меню":
                    state = 1
                    continue

            print("<-------------------------------->")
            print("Ожидание ответа...")
            print("<-------------------------------->\n")
            print(request_search(request_user, bot_id))




