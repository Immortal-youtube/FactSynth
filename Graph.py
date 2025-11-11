import matplotlib.pyplot as plt
import numpy as np
import mysql.connector as ms
mydb = ms.connect(host='localhost', user='root', password='ansh070708', database = 'QuizDatabase')
def GraphScores(Scores,user):
    graphvals = []
    graphtops = []
    cur = mydb.cursor()
    print(type(user))
    cur.execute("SELECT ScoreData FROM quizplayers WHERE Username = %s", (user,))
    print("SELECT ScoreData FROM quizplayers WHERE Username = %s")
    lines = cur.fetchone()
    print(lines)
    for item in lines[0].split(sep='|'):
        try:
            graphvals.append(float(item.split(sep=',')[0]))
            graphtops.append((item.split(sep=',')[1]))

        except Exception:
            break

    x = np.array(graphtops)
    y = np.array(graphvals)

    plt.plot(x, y, marker='o')
    plt.title("Your Quiz Score Graph")
    plt.xlabel("Topic")
    plt.ylabel("Percentage")
    plt.ylim(0, 100)
    plt.show()
