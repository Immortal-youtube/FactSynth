from customtkinter import *
from tkinter.font import *
import SL
from FloatingSpinbox import *
import requests
import json
import Graph
import mysql.connector

root= CTk()
frame1 = CTkFrame(root)
frame2 = CTkFrame(root)
root.title("FactSynth")
frame3 = CTkFrame(root)
my_font = CTkFont(family="Helvetica", size=20, weight="bold")
frame4 = CTkFrame(root)
frame_diff = CTkFrame(root)
frame5 = CTkFrame(root)
frame6 = CTkFrame(root)
answered = False

def start_quiz(a,b):
    global username
    username = a
    if SL.Login(a,b):

        print(bool(frame2.winfo_manager()))
        frame2.pack_forget()
        print(bool(frame2.winfo_manager()))
        global spinbox_1
        spinbox_1 = FloatSpinbox(frame3, width=150, step_size=1)  # Parent is frame3

        my_font = CTkFont(family="Helvetica", size=20, weight="bold")

        text_l = CTkLabel(frame3, text="Enter no. of questions: ", font=my_font)
        submit = CTkButton(frame3, text="submit", command=lambda: loopend(), font=my_font, corner_radius=20)

        text_l.pack()
        spinbox_1.pack(padx=20, pady=20)
        submit.pack()
        frame3.pack(padx=20, pady=20)
        spinbox_1.set(0)
        frame3.update()
def loopend():
    global questions_amt
    questions_amt = spinbox_1.get()
    frame3.pack_forget()
    
    my_font = CTkFont(family="Helvetica", size=20, weight="bold")
    text_l = CTkLabel(frame4,text="Choose Category: ",font=my_font)
    

    choices = '''Int	Category
    0	All categories
    1	General Knowledge
    2	Entertainment: Books
    3	Entertainment: Film
    4	Entertainment: Music
    5	Entertainment: Musicals & Theatres
    6	Entertainment: Television
    7	Entertainment: Video Games
    8	Entertainment: Board Games
    9	Science & Nature
    10	Science: Computers
    11	Science: Mathematics
    12	Mythology
    13	Sports
    14	Geography
    15	History
    16	Politics
    17	Art
    18	Celebrities
    19	Animals
    20	Vehicles
    21	Entertainment: Comics
    22	Science: Gadgets
    23	Entertainment: Japanese Anime & Manga
    24	Entertainment: Cartoon & Animations'''
    choices_l = CTkLabel(frame4,text=choices,font=my_font,justify="left")
    entry = CTkEntry(master=frame4, placeholder_text="Enter Choice No.: ")
    submit = CTkButton(frame4,text="Submit",command=lambda:assignCategory(entry.get()),font=my_font,corner_radius=20)
    text_l.pack()
    choices_l.pack()
    entry.pack()
    submit.pack()
    frame4.pack()
def assignCategory(pl):
    import Quiz
    import SL
    global category
    category = int(pl)
    call(SL.user,int(questions_amt),category,frame4)
def difficulty(hardness):
    frame_diff.pack_forget()
    global difficulty_mode 
    difficulty_mode = hardness
    print(hardness)
    continue_quiz()


def call(UE,qns,cat,frame):
    frame4.pack_forget()
    global QNum
    score = 0

    QNum = qns
    print('''Int	Category
    0	All categories
    1	General Knowledge
    2	Entertainment: Books
    3	Entertainment: Film
    4	Entertainment: Music
    5	Entertainment: Musicals & Theatres
    6	Entertainment: Television
    7	Entertainment: Video Games
    8	Entertainment: Board Games
    9	Science & Nature
    10	Science: Computers
    11	Science: Mathematics
    12	Mythology
    13	Sports
    14	Geography
    15	History
    16	Politics
    17	Art
    18	Celebrities
    19	Animals
    20	Vehicles
    21	Entertainment: Comics
    22	Science: Gadgets
    23	Entertainment: Japanese Anime & Manga
    24	Entertainment: Cartoon & Animations''')
    global Category
    Category = cat
    print(Category,QNum)

    easy = CTkButton(frame_diff,text="easy",command=lambda:difficulty("easy"),font=my_font,corner_radius=20)
    medium = CTkButton(frame_diff,text="medium",command=lambda:difficulty("medium"),font=my_font,corner_radius=20)
    hard = CTkButton(frame_diff,text="hard",command=lambda:difficulty("hard"),font=my_font,corner_radius=20)
    easy.pack(pady=(5,0))
    medium.pack(pady=(5,0))
    hard.pack(pady=(5,0))
    frame_diff.pack()

def aftercall(UE,cat,percentage):
    
    CategoryDict = {0: 'All categories',
                    1:'General Knowledge',
                    2: 'Entertainment: Books',
                    3:'Entertainment: Film',
                    4:'Entertainment: Music',
                    5:'Entertainment: Musicals & Theatres',
                    6:'Entertainment: Television',
                    7:'Entertainment: Video Games',
                    8:'Entertainment: Board Games',
                    9:'Science & Nature',
                    10:'Science: Computer',
                    11:'Science: Mathematic',
                    12:'Mythology',
                    13:'Sports',
                    14:'Geography',
                    15:'History',
                    16:'Politics',
                    17:'Art',
                    18:'Celebrities',
                    19:'Animals',
                    20:'Vehicles',
                    21:'Entertainment: Comics',
                    22:'Science: Gadgets',
                    23:'Entertainment: Japanese Anime & Manga',
                    24:'Entertainment: Cartoon & Animations'}

    database = mysql.connector.connect(host='localhost', user='root', password='ansh070708', database='QuizDatabase')
    cursor = database.cursor()

    cursor.execute('SELECT ScoreData FROM QuizPlayers WHERE Username = %s', (UE,))
    result = cursor.fetchone()
    result = result[0]
    result += str(f"{percentage},{CategoryDict[cat]}|")
    query = "UPDATE QuizPlayers SET ScoreData = %s WHERE Username = %s"
    values = (result, UE)
    cursor.execute(query,values)
    database.commit()
    Graph.GraphScores("Scores",UE)

def view_scores(percentage):
    aftercall(percentage=percentage,UE=username,cat=Category)

def final_responses(responses):
    l = [i for i in responses if i[1]]
    print(f"Your score is: {len(l)}")
    question_label = CTkLabel(frame6,text=f"Your score is: {len(l)}",font=my_font)
    percentage_label = CTkLabel(frame6,text=f"{len(l)/len(responses)*100}",font=my_font)
    graphbutton = CTkButton(frame6,text="Analyze Previous Performance",command=lambda:view_scores(len(l)/len(responses)*100),font=my_font)
    question_label.pack()
    percentage_label.pack()
    graphbutton.pack()
    frame6.pack()

responses = []
questions_answered = 0
def check_response(frame:CTkFrame,option:CTkButton,correct):
    global questions_answered
    responses.append([option._text,option._text == correct])
    print(responses)
    questions_answered += 1
    frame.pack_forget()
    if questions_answered == questions_amt:
        final_responses(responses)
        frame5.pack_forget()
def take_response(options,question,correct):
    frame5lower = CTkFrame(frame5)
    question_label = CTkLabel(frame5lower,text=question,font=my_font)
    question_label.pack(pady=(5,0))
    a = CTkButton(frame5lower,text=list(options)[0],command=lambda:check_response(frame5lower,a,correct),font=my_font,corner_radius=20)
    b = CTkButton(frame5lower,text=list(options)[1],command=lambda:check_response(frame5lower,b,correct),font=my_font,corner_radius=20)
    c = CTkButton(frame5lower,text=list(options)[2],command=lambda:check_response(frame5lower,c,correct),font=my_font,corner_radius=20)
    d = CTkButton(frame5lower,text=list(options)[3],command=lambda:check_response(frame5lower,d,correct),font=my_font,corner_radius=20)
    a.pack(pady=(5,0))
    b.pack(pady=(5,0))
    c.pack(pady=(5,0))
    d.pack(pady=(5,0))
    frame5lower.pack()
    frame5.pack()    

def continue_quiz():
    global answered
    Mode = difficulty_mode

    l = f"https://opentdb.com/api.php?amount={str(QNum)}&category={str(Category + 8)}&difficulty={Mode}&type=multiple"
    print(l)
    response = requests.get(f"https://opentdb.com/api.php?amount={str(QNum)}&category={str(Category + 8)}&difficulty={Mode}&type=multiple")
    data = json.loads(response.text)
    questions = data['results']
    for i in range(QNum):
        #pprint.pp(questions[i])
        
        qn = f"{i+1}." + questions[i]['question']
        options = set()
        for j in questions[i]['incorrect_answers']:
            options.add(j)
        options.add(questions[i]['correct_answer'])
        take_response(options,qn,questions[i]['correct_answer'])
        print(responses)

def info_collect_signup():
    frame1.pack_forget()
    
    entry = CTkEntry(master=frame2, placeholder_text="Enter Username")
    entry2 = CTkEntry(master=frame2, placeholder_text="Enter password",show="*")
    submit = CTkButton(frame2,text="Submit",command=lambda:SL.SignUp(entry.get(),entry2.get(),frame2,frame1),font=my_font,corner_radius=20)
    entry.pack(pady=(10,0),padx=100)
    entry2.pack(pady=(10,0),padx=100)
    submit.pack()
    frame2.pack()
    
def info_collect_login():
    frame1.pack_forget()
    entry = CTkEntry(master=frame2, placeholder_text="Enter Username")
    entry2 = CTkEntry(master=frame2, placeholder_text="Enter password",show="*")
    submit = CTkButton(frame2,text="Submit",command=lambda:start_quiz(entry.get(),entry2.get()),font=my_font,corner_radius=20)
    entry.pack(pady=(10,0),padx=100)
    entry2.pack(pady=(10,0),padx=100)
    submit.pack()
    frame2.pack()

title = CTkLabel(frame1,text="Welcome to FactSynth",font=my_font)
signup = CTkButton(frame1,text="Signup",command=lambda:info_collect_signup(), font=my_font,corner_radius=20)
login = CTkButton(frame1,text="Login",command=lambda:info_collect_login(),font=my_font,corner_radius=20)
title.pack()
root.iconbitmap("image.ico")
signup.pack(pady=(10,0),padx=100)
login.pack(pady=(10,0),padx=100)
frame1.pack()
if __name__ == "__main__":
    root.mainloop()
    