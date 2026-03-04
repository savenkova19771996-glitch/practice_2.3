import psutil
from tkinter import *

def monitor_resources():

    result_text.delete(1.0, END)

    monitoring_CPU = psutil.cpu_percent(interval=1)
    monitoring_OZU = psutil.virtual_memory()
    disk = psutil.disk_usage('/')


    result_text.insert(END, f"CPU загружен на: {monitoring_CPU}%\n")
    result_text.insert(END, f"Памяти использовано: {monitoring_OZU.percent}%\n")
    result_text.insert(END, f"Загруженность диска: {disk.percent}%\n")
    result_text.insert(END, "ОБНОВЛЕНИЕ КАЖДЫЕ 5 СЕКУНД\n")
    result_text.insert(END, "-" * 30 + "\n")


    root.after(5000, monitor_resources)


root = Tk()
root.title("Системный монитор")
root.geometry("400x300")

label = Label(root, text="Системный монитор", font=("PT Astra Serif", 14))
label.pack(pady=5)

check_button = Button(root, text="Запустить мониторинг", command=monitor_resources)
check_button.pack(pady=5)

result_text = Text(root, width=50, height=15)
result_text.pack()

root.mainloop()
