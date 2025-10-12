import tkinter as tk

def celsius_to_fahrenheit():
        celsius = float(entry.get())
        fahrenheit = (celsius * 9/5) + 32
        output_label.config(text=f"{celsius:.2f}C = {fahrenheit:.2f}F")

window = tk.Tk()
window.title("Temperature Converter")
window.geometry("400x250")
window.insert(0,"Enter here :")
window.configure(bg="#f0f0f0")

entry_font = ("Helvetica", 12)
button_font = ("Helvetica", 12, "bold")
label_font = ("Helvetica", 12)

# Entry box
entry = tk.Entry(window, width=30, font=entry_font, fg="grey", bg="white")
entry.pack(pady=20)

# Output label
output_label = tk.Label(window, text="", bg="#f0f0f0", fg="black", font=label_font)
output_label.pack(pady=10)

# Button
button = tk.Button(window, text="Convert to Fahrenheit", font=button_font, bg="#4CAF50", fg="white", 
                   padx=10, pady=5, command=celsius_to_fahrenheit)
button.pack()

window.mainloop()
