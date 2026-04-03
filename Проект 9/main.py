lang = input("Выберите язык - RU/EN: ")
message = input("Введите сообщение: ")
ALPHABET_RU = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
ALPHABET_ENG = 'abcdefghijklmnopqrstuvwxyz'

chiper = []
result = ""

step = int(input("Введите шаг кодировки: "))

if lang.upper() == "RU":
    for symbol in message.lower():
        index = ALPHABET_RU.find(symbol)
        chiper.append(index + step)
    print("Шифр:", chiper)

    for symbol in chiper:
        result += ALPHABET_RU[symbol - step]
    print("Вы отправили:", result)

elif lang.upper() == "EN":
    for symbol in message.lower():
        index = ALPHABET_ENG.find(symbol)
        chiper.append(index + step)
    print("Шифр:", chiper)

    for symbol in chiper:
        result += ALPHABET_ENG[symbol - step]
    print("Вы отправили:", result)

else:
    print("Выберите язык заново")
