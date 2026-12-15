import customtkinter
from customtkinter import filedialog

app = customtkinter.CTk()
app.title("Greeting")
app.geometry("1000x750")

with open ("launch.sh","r") as file:
    lines = file.readlines()

def selectdirectory():
        filename = filedialog.askdirectory()
        lines[12] = 'Path="' + filename + '/$N.png' + '"' + '\n'
        print(lines[12])

        with open ("launch.sh","w") as file:
            file.writelines(lines)

button = customtkinter.CTkButton(app, text="my button", command=selectdirectory)
button.pack(padx=20, pady=20)

app.mainloop()
