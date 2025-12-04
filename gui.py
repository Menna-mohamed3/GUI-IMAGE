from tkinter import *

root = Tk()
root.title("Temperature")
root.geometry("400x300")
root.config(bg="#f7f7f8")   

title_label = Label(root, text="Calculate in Fahrenheit", font="Helvetica 16 bold", bg="#f0f1f1")
title_label.pack(pady=20)
 
celsius_entry = Entry(root, width=20, font="Helvetica 12")
celsius_entry.pack(pady=10, ipady=5)

 
def convert_temp():
    c = celsius_entry.get()     

    if c == "":                      
        result_label.config(text="Please enter a value!")
    else:
        f = (float(c) * 9/5) + 32      
        result_label.config(text=str(c) + " °C = " + str(round(f, 2)) + " °F")

 
convert_button = Button(
    root,
    text="Convert",
    fg="white",
    bg="#2C762E",
    font="Helvetica 12 bold",
    padx=20,
    pady=5,
    command=convert_temp
)
convert_button.pack(pady=10)

result_label = Label(root, text="", font="Helvetica 12 bold", bg="#e6f2ff")
result_label.pack(pady=10)

exit_button = Button(
    root,
    text="Exit",
    fg="white",
    bg="#a1241b",
    font="Helvetica 12 bold",
    padx=20,
    pady=5,
    command=root.destroy
)
exit_button.pack(pady=10)

root.mainloop()
