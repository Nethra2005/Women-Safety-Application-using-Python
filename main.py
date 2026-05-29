from tkinter import *
from tkinter import messagebox
import geocoder
import winsound
import threading

root = Tk()

root.title("Women Safety Application")
root.geometry("500x500")
root.config(bg="white")

def play_alarm():

    winsound.Beep(1000, 1000)

def sos_alert():

    g = geocoder.ip('me')

    latitude = g.latlng[0]
    longitude = g.latlng[1]

    maps_link = f"https://maps.google.com/?q={latitude},{longitude}"

    print("Emergency Alert Activated!")
    print("Location:", maps_link)

    threading.Thread(target=play_alarm).start()

    messagebox.showwarning(
        "SOS ALERT",
        f"Emergency Alert Activated!\n\n"
        f"Location:\n{maps_link}\n\n"
        f"Emergency Number: 112"
    )

title = Label(root,
              text="Women Safety Application",
              font=("Arial",22,"bold"),
              bg="white")

title.pack(pady=30)

sos_button = Button(root,
                    text="SOS",
                    bg="red",
                    fg="white",
                    font=("Arial",28,"bold"),
                    width=10,
                    height=2,
                    command=sos_alert)

sos_button.pack(pady=80)

root.mainloop()