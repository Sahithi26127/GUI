import tkinter as tk  

wn = tk.Tk()  
wn.config(bg="sky blue")  
wn.geometry("300x300")  

hello_button = tk.Button(wn, text="click me....", fg="black", bg="purple", font=("Arial", 45))  
hello_button.pack()  

wn.mainloop()
