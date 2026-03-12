import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
LEVEL1_PASSWORD = "img2.png"
LEVEL2_PASSWORD = ["img3.png","img1.png","img4.png"]
CLICK_X1 = 80
CLICK_X2 = 200
CLICK_Y1 = 80
CLICK_Y2 = 200
images = ["img1.png","img2.png","img3.png","img4.png"]
attempts = 2
user_sequence = []
def open_secret():
    try:
        os.startfile("secret.txt")
    except Exception:
        messagebox.showinfo("Info","secret.txt not found in project folder")
def dashboard():
    dash = tk.Tk()
    dash.title("Secure Dashboard")
    dash.geometry("400x250")
    title = tk.Label(dash,text="Welcome!",font=("Arial",20),fg="green")
    title.pack(pady=20)
    info = tk.Label(dash,text="Authentication Successful",font=("Arial",14))
    info.pack()
    open_btn = tk.Button(dash,text="Open Secret File",width=20,command=open_secret)
    open_btn.pack(pady=20)
    logout_btn = tk.Button(dash,text="Logout",width=20,command=dash.destroy)
    logout_btn.pack()
    dash.mainloop()
def level3():
    window = tk.Tk()
    window.title("Level 3 - Click Point Password")
    def click(event):
        global attempts
        x = event.x
        y = event.y
        if CLICK_X1 < x < CLICK_X2 and CLICK_Y1 < y < CLICK_Y2:
            messagebox.showinfo("Success","Authentication Successful")
            window.destroy()
            dashboard()
        else:
            attempts -= 1
            if attempts <= 0:
                messagebox.showerror("Authentication Failed","No attempts left")
                window.destroy()
            else:
                messagebox.showwarning("Wrong Click",f"Attempts left: {attempts}")
    image = Image.open("images/img1.png")
    image = image.resize((300,300))
    photo = ImageTk.PhotoImage(image)
    label = tk.Label(window,image=photo)
    label.image = photo
    label.pack()
    label.bind("<Button-1>",click)
    window.mainloop()
def level2():
    global user_sequence
    user_sequence = []
    window = tk.Tk()
    window.title("Level 2 - Image Sequence")
    def select(img):
        global attempts
        user_sequence.append(img)
        if len(user_sequence) == 3:
            if user_sequence == LEVEL2_PASSWORD:
                window.destroy()
                level3()
            else:
                attempts -= 1
                if attempts <= 0:
                    messagebox.showerror("Authentication Failed","No attempts left")
                    window.destroy()
                else:
                    messagebox.showwarning("Wrong Sequence",f"Attempts left: {attempts}")
                    user_sequence.clear()
    info = tk.Label(window,text="Select 3 images in correct order",font=("Arial",12))
    info.pack()
    frame = tk.Frame(window)
    frame.pack()
    for img in images:
        image = Image.open("images/" + img)
        image = image.resize((120,120))
        photo = ImageTk.PhotoImage(image)
        btn = tk.Button(frame,image=photo,command=lambda i=img:select(i))
        btn.image = photo
        btn.pack(side="left",padx=10,pady=10)
    window.mainloop()
def level1():
    window = tk.Tk()
    window.title("Level 1 - Select Correct Image")
    def check(img):
        global attempts
        if img == LEVEL1_PASSWORD:
            window.destroy()
            level2()
        else:
            attempts -= 1
            if attempts <= 0:
                messagebox.showerror("Authentication Failed","No attempts left")
                window.destroy()
            else:
                messagebox.showwarning("Wrong Image",f"Attempts left: {attempts}")
    info = tk.Label(window,text="Select the correct image",font=("Arial",12))
    info.pack()
    frame = tk.Frame(window)
    frame.pack()
    for img in images:
        image = Image.open("images/" + img)
        image = image.resize((120,120))
        photo = ImageTk.PhotoImage(image)
        btn = tk.Button(frame,image=photo,command=lambda i=img:check(i))
        btn.image = photo
        btn.pack(side="left",padx=10,pady=10)
    window.mainloop()
def start():
    start_win = tk.Tk()
    start_win.title("Image Password Authentication")
    start_win.geometry("400x200")
    title = tk.Label(start_win,text="Three Level Authentication",font=("Arial",18))
    title.pack(pady=30)
    start_btn = tk.Button(start_win,text="Start Login",width=20,command=lambda:[start_win.destroy(),level1()])
    start_btn.pack()
    start_win.mainloop()
start()