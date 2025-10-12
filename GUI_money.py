import tkinter as tk
def dollars_to_rupees():
    dollar = float(entry.get())
    rupees = dollar * 64
    output_label.config(text=f"{dollar}$ = {rupees}₹")
    
window = tk.Tk()
window.title("Currency converter")
window.geometry("400x250")
window.configure(bg = "Light blue")

entry_font = ("Helvetica", 12)
button_font = ("Helvetica", 12, "bold")
label_font = ("Helvetica", 12)

# Entry box
entry = tk.Entry(window, width=30, font=entry_font, fg="grey", bg="white")
entry.pack(pady=20)

# Output label
output_label = tk.Label(window, text="", bg="White", fg="black", font=label_font)
output_label.pack(pady=10)

# Button
button = tk.Button(window, text="Convert to rupees", font=button_font, bg="#4CAF50", fg="white", 
                   padx=10, pady=5, command=dollars_to_rupees)
button.pack()

window.mainloop()
