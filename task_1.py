import requests
from requests.exceptions import ConnectionError
from tkinter import *



def check_urls():
    status_code = {
        200: "доступен",
        202: "запрос принят",
        404: "не найден",
        500: "не доступен",
        403: "вход запрещён"
    }

    result_text.delete(1.0, END)

    try:
        k = requests.get('https://github.com/')
        choice_1 = k.status_code
        status_text = status_code.get(choice_1, f"код {choice_1}")
        result_text.insert(END, f"1) {k.url} - {status_text} - {choice_1}\n")
    except ConnectionError:
        result_text.insert(END, f"1) https://github.com/ - не доступен - нет соединения\n")

    try:
        site2 = requests.get('https://www.binance.com/en')
        choice_2 = site2.status_code
        status_text_2 = status_code.get(choice_2, f"код {choice_2}")
        result_text.insert(END, f"2) {site2.url} - {status_text_2} - {choice_2}\n")
    except ConnectionError:
        result_text.insert(END, f"2) https://www.binance.com/en - не доступен - нет соединения\n")

    try:
        site3 = requests.get('https://tomtit.tomsk.ru/')
        choice_3 = site3.status_code
        status_text_3 = status_code.get(choice_3, f"код {choice_3}")
        result_text.insert(END, f"3) {site3.url} - {status_text_3} - {choice_3}\n")
    except ConnectionError:
        result_text.insert(END, f"3) https://tomtit.tomsk.ru/ - не доступен - нет соединения\n")

    try:
        site4 = requests.get('https://jsonplaceholder.typicode.com/')
        choice_4 = site4.status_code
        status_text_4 = status_code.get(choice_4, f"код {choice_4}")
        result_text.insert(END, f"4) {site4.url} - {status_text_4} - {choice_4}\n")
    except ConnectionError:
        result_text.insert(END, f"4) https://jsonplaceholder.typicode.com/ - не доступен - нет соединения\n")

    try:
        site5 = requests.get('https://moodle.tomtit-tomsk.ru')
        choice_5 = site5.status_code
        status_text_5 = status_code.get(choice_5, f"код {choice_5}")
        result_text.insert(END, f"5) {site5.url} - {status_text_5} - {choice_5}\n")
    except ConnectionError:
        result_text.insert(END, f"5) https://moodle.tomtit-tomsk.ru - не доступен - нет соединения\n")


root = Tk()
root.title("Проверка доступа к сайтам")
root.geometry("700x400")

label = Label(root, text="Проверка доступа к сайтам", font=("PT Astra Serif", 14))
label.pack(pady=10)

check_button = Button(root, text="Проверить ", command=check_urls,
                         bg="green", font=("PT Astra Serif", 10))
check_button.pack(pady=5)


result_text = Text(root, width=80, height=15, font=("PT Astra Serif", 15))
result_text.pack()

root.mainloop()