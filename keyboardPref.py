# Importing libraries 
import os 
import tkinter as tk
from tkinter.simpledialog import askstring
from tkinter import messagebox

root = tk.Tk()   # Hide the main Tkinter window
root.withdraw()  # Hide the main Tkinter window

# Pop up window asking for your keyboard
keyboard = askstring("One second", "Which keyboard are you using?") 

# Setting  keyboard based on your answer
if keyboard == "gb" or  keyboard == "GB":
    os.system('setxkbmap gb') 
    messagebox.showinfo("All good", "You are using GB keyboard")
elif keyboard == "es" or keyboard == "ES":
    os.system('setxkbmap es')
    messagebox.showinfo("Todo bien", "You are using Spanish keyboard")
else:
    messagebox.showerror("Error", "Invalid option, keyboard set to default")

#####END#######
# Notes:
# - You can add your own keyboard layouts by duplicating one of the conditions above.
# - Example for French keyboard:
#
# if keyboard.lower() == "fr":
#     os.system("setxkbmap fr")
#     messagebox.showinfo("All good", "Your keyboard is set to French")
#
# - Remember to update the message to match your language or preference.
