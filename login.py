from tkinter import *
from tkinter import messagebox

root = Tk()

root.title("Login")
root.geometry("400x400")
root.config(bg="white")

def login():

    username = user_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "1234":

        messagebox.showinfo("Login", "Login Successful")

        root.destroy()

        import main

    else:

        messagebox.showerror("Error", "Invalid Username or Password")


Label(root,
      text="Women Safety Login",
      font=("Arial",20,"bold"),
      bg="white").pack(pady=30)

Label(root,
      text="Username",
      bg="white",
      font=("Arial",12)).pack()

user_entry = Entry(root,width=30)
user_entry.pack(pady=10)

Label(root,
      text="Password",
      bg="white",
      font=("Arial",12)).pack()

pass_entry = Entry(root,show="*",width=30)
pass_entry.pack(pady=10)

Button(root,
       text="Login",
       bg="blue",
       fg="white",
       font=("Arial",14),
       command=login).pack(pady=30)

root.mainloop()