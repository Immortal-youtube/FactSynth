import requests
import json
import threading
import Graph
import mysql.connector
database = mysql.connector.connect(host = 'localhost', user = 'root', password = 'ansh070708', database = 'QuizDatabase')
cursor = database.cursor()






