import os
import qrcode
from tkinter import *
from tkinter import messagebox
from datetime import datetime


def generate_qr():
    data = entry.get().strip()

    if not data:
        messagebox.showerror("Error", "Please enter text or URL!")
        return

    try:
        # Create output folder if it doesn't exist
        os.makedirs("output", exist_ok=True)

        # Generate QR Code
        qr = qrcode.make(data)

        filename = f"output/qr_gui_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        qr.save(filename)

        messagebox.showinfo("Success", f"QR Saved as\n{filename}")

        # Clear the input field after saving
        entry.delete(0, END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- GUI ---------------- #
root = Tk()
root.title("QR Code Generator")
root.geometry("400x250")
root.configure(bg="#222222")
root.resizable(False, False)

Label(
    root,
    text="Enter Text or URL",
    font=("Arial", 14, "bold"),
    bg="#222222",
    fg="white"
).pack(pady=15)

entry = Entry(root, font=("Arial", 14), width=30)
entry.pack(pady=10)

Button(
    root,
    text="Generate QR",
    font=("Arial", 14),
    command=generate_qr,
    bg="green",
    fg="white",
    width=15
).pack(pady=20)

root.mainloop()