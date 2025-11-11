import mysql.connector
import customtkinter
from customtkinter import *
database = mysql.connector.connect(host = 'localhost', user = 'root', password = 'ansh070708', database = 'QuizDatabase')
cursor = database.cursor()

def SignUp(UEs, PEs,frame:CTkFrame,frame_original:CTkFrame):
    global user
    user = UEs
    
    global UE, PE

    database = mysql.connector.connect(host='localhost', user='root', password='ansh070708', database = 'QuizDatabase')
    cursor = database.cursor()
    
    cm = 'INSERT INTO QuizPlayers (Username, Password, ScoreData) VALUES (%s,%s,%s)'
    
    cursor.execute('SELECT * FROM QuizPlayers')
    info = cursor.fetchall()
    
    
    for i in info:
        if i[0] == UEs:
            print('Username already exists')
            my_font = CTkFont(family="Helvetica", size=20, weight="bold")
            label = CTkLabel(frame,text="Already Exists",font=my_font)
            label.pack()
            database.commit()
            return
    else: 
        cursor.execute(cm, (UEs, PEs, ""))
        for i in (frame.pack_slaves()):
            i.pack_forget()
        frame.pack_forget()
        frame_original.pack()
        database.commit()
        
    return

def Login(UEs, PEs):
    import GUI
    print(UEs,PEs)
    global user
    user = UEs
    
    global UE2, PE2

    database = mysql.connector.connect(host='localhost', user='root', password='ansh070708', database = 'QuizDatabase')
    cursor = database.cursor()
    
    cursor.execute('SELECT * FROM QuizPlayers')
    info = cursor.fetchall()
    print(info)

    for i in info:
        if i[0] == UEs and i[1] == PEs:
            return True
    return False
database.commit()