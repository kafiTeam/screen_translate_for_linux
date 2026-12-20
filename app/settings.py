import customtkinter
from customtkinter import filedialog

app = customtkinter.CTk()
app.title("Setting")
app.geometry("1920x1080")

with open ("launch.sh","r") as file:
    lines = file.readlines()

    def selectdirectory():
        filename = filedialog.askdirectory()
        lines[12] = 'Path="' + filename + '/$N.png' + '"' + '\n'
        print(lines[12])

        with open ("launch.sh","w") as file:
            file.writelines(lines)

    def finallyout ():
        pass

frame = customtkinter.CTkFrame(app)
frame.pack(pady=(40, 0))

button1 = customtkinter.CTkButton(frame, text="Шлях вихідного фото", command=selectdirectory)
button2 = customtkinter.CTkButton(frame, text="Шлях переведеного фото", command=finallyout)

option1 = customtkinter.CTkOptionMenu(app,values = ["Англійська", "Російська", "Українська"])
option2 = customtkinter.CTkOptionMenu(app,values = ["Українська", "Російська", "Англійська"])

option1.pack(anchor="n",side="left",padx=20, pady=20)
option2.pack(anchor="n",side="right",padx=20, pady=20)

button1.pack(side="left",padx=20, pady=20)
button2.pack(side="right",padx=20, pady=20)

app.mainloop()
