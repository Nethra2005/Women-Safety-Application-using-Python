from tkinter import *
from tkinter import messagebox
import geocoder
import winsound
import threading
import cv2
import pyttsx3
import sqlite3

# DATABASE

conn = sqlite3.connect('women_safety.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS alerts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT
)
''')

conn.commit()

# MAIN WINDOW

root = Tk()

root.title("Women Safety Application")
root.geometry("600x650")
root.config(bg="white")

# VOICE ENGINE

engine = pyttsx3.init()

# FUNCTIONS

def play_alarm():

    for i in range(3):
        winsound.Beep(1000, 700)

def voice_alert():

    engine.say("Emergency Alert Activated")
    engine.runAndWait()

def sos_alert():

    g = geocoder.ip('me')

    latitude = g.latlng[0]
    longitude = g.latlng[1]

    maps_link = f"https://maps.google.com/?q={latitude},{longitude}"

    print("Emergency Alert Activated!")
    print("Location:", maps_link)

    # SAVE TO DATABASE

    cursor.execute(
        "INSERT INTO alerts(location) VALUES(?)",
        (maps_link,)
    )

    conn.commit()

    # ALARM

    threading.Thread(target=play_alarm).start()

    # VOICE

    threading.Thread(target=voice_alert).start()

    # POPUP

    messagebox.showwarning(
        "SOS ALERT",
        f"Emergency Alert Activated!\n\n"
        f"Location:\n{maps_link}\n\n"
        f"Emergency Number: 112"
    )

def open_camera():

    cam = cv2.VideoCapture(0)

    while True:

        ret, frame = cam.read()

        cv2.imshow("Emergency Camera", frame)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()

def fake_call():

    call = Toplevel(root)

    call.geometry("300x400")
    call.title("Incoming Call")

    Label(call,
          text="MOM CALLING...",
          font=("Arial",24,"bold"),
          fg="green").pack(pady=80)

    Button(call,
           text="Accept",
           bg="green",
           fg="white",
           font=("Arial",16)).pack(pady=20)

    Button(call,
           text="Reject",
           bg="red",
           fg="white",
           font=("Arial",16),
           command=call.destroy).pack(pady=20)

# LOGIN FUNCTION

def login():

    username = user_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "1234":

        login_frame.pack_forget()

        app_frame.pack(fill="both", expand=True)

    else:

        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )

# LOGIN FRAME

login_frame = Frame(root, bg="white")

login_frame.pack(fill="both", expand=True)

Label(login_frame,
      text="Women Safety Login",
      font=("Arial",22,"bold"),
      bg="white").pack(pady=30)

Label(login_frame,
      text="Username",
      bg="white",
      font=("Arial",12)).pack()

user_entry = Entry(login_frame, width=30)

user_entry.pack(pady=10)

Label(login_frame,
      text="Password",
      bg="white",
      font=("Arial",12)).pack()

pass_entry = Entry(login_frame,
                   show="*",
                   width=30)

pass_entry.pack(pady=10)

Button(login_frame,
       text="Login",
       bg="blue",
       fg="white",
       font=("Arial",14),
       command=login).pack(pady=30)

# MAIN APP FRAME

app_frame = Frame(root, bg="white")

Label(app_frame,
      text="Women Safety Application",
      font=("Arial",24,"bold"),
      bg="white").pack(pady=20)

Button(app_frame,
       text="SOS",
       bg="red",
       fg="white",
       font=("Arial",28,"bold"),
       width=10,
       height=2,
       command=sos_alert).pack(pady=30)

Button(app_frame,
       text="Open Camera",
       bg="black",
       fg="white",
       font=("Arial",16),
       width=20,
       command=open_camera).pack(pady=15)

Button(app_frame,
       text="Fake Call",
       bg="green",
       fg="white",
       font=("Arial",16),
       width=20,
       command=fake_call).pack(pady=15)

Label(app_frame,
      text="Emergency Helpline: 112",
      font=("Arial",16),
      bg="white").pack(pady=40)

root.mainloop()