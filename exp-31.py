Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> from tkinter import *
from tkinter import messagebox

# Create window
root = Tk()
root.title("Registration Form")
root.geometry("400x400")

# Function to submit data
def submit():
    name = entry_name.get()
    email = entry_email.get()
    password = entry_password.get()
    gender = gender_var.get()

    if name == "" or email == "" or password == "":
        messagebox.showwarning("Error", "All fields are required!")
    else:
        messagebox.showinfo("Success", "Registration Successful!")
        print("Name:", name)
        print("Email:", email)
        print("Password:", password)
        print("Gender:", gender)

# Labels and Entries
Label(root, text="Registration Form", font=("Arial", 16)).pack(pady=10)

Label(root, text="Name").pack()
entry_name = Entry(root)
entry_name.pack()

Label(root, text="Email").pack()
entry_email = Entry(root)
entry_email.pack()

Label(root, text="Password").pack()
entry_password = Entry(root, show="*")
entry_password.pack()

# Gender Radio Buttons
Label(root, text="Gender").pack()
gender_var = StringVar()
Radiobutton(root, text="Male", variable=gender_var, value="Male").pack()
Radiobutton(root, text="Female", variable=gender_var, value="Female").pack()

# Submit Button
Button(root, text="Submit", command=submit).pack(pady=10)

# Run the GUI
root.mainloop()
