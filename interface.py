import customtkinter
from PIL import Image

app = customtkinter.CTk()
app.title("Greeting")
app.geometry("1000x750")

Counter = open("counter.txt","r")
Read1 = Counter.read().strip()
Path = "media/" + Read1 + ".png"

img = customtkinter.CTkImage(Image.open(Path), size=(1000, 750))
customtkinter.CTkLabel(app, image=img, text="").pack()
app.mainloop()
