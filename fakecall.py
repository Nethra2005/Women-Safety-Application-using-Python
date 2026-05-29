from tkinter import *

root = Tk()

root.title("Fake Call")
root.geometry("300x400")

Label(root,
      text="MOM CALLING...",
      font=("Arial",24,"bold"),
      fg="green").pack(pady=80)

Button(root,
       text="Accept",
       bg="green",
       fg="white",
       font=("Arial",16)).pack(pady=20)

Button(root,
       text="Reject",
       bg="red",
       fg="white",
       font=("Arial",16),
       command=root.destroy).pack(pady=20)

root.mainloop()