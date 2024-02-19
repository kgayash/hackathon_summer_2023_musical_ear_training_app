#Krrish Gayash
#Ear Training Excercise


import time
import random
import sqlite3

# sqlite3 databases to store your scores to see your learning
conn = sqlite3.connect("ear_training.db")
c = conn.cursor()

def print_data():
    for i in c.fetchall():
        print(i)

def select(table):
    c.execute(f"select * from {table}")

#Module PySineWave is used to generate a smooth sound for a given pitch and duration
from pysinewave import SineWave

#Function to play a note
def notes(pitch,duration):
    # Create a sine wave, with a given pitch
    sinewave = SineWave(pitch)
    # Turn the sine wave on.
    sinewave.play()
    time.sleep(duration) # it will play for the duration of the sleep
    sinewave.stop() # stop playing the sinewave
    return

score = 0

#Main DataStructure(Dictionary)
#Stores pitches and note names as key value pairs
note_pitches = {0:"C",1:["CS","DF"],2:"D",3:["DS","EF"],4:["E","FF"],
                5:["ES","F"],6:["FS","GF"],7:"G",8:["GS","AF"],9:"A",
                10:["AS","BF"],11:["B","CF"],12:"BS"}    

#Each excercise tests you on 7 random notes
#You get a score on how many you got correct

for i in range(1,8):
    pitch_num = random.randint(20,60)
    notes(pitch_num,0.7)
    
    time.sleep(0.2)
    
    u_ans = input("Please guess the the name of this note represented in a sound: ")
    if u_ans in note_pitches[pitch_num%12]: #Pitches range from 0-127, but repeat in groups of 12
                                            #A single pitch can return a list of two note values; answer in list –> correct
        score += 1
print(f"You have achieved a score of {score}/7")

# created a simple table
c.execute("create table if not exists Scores(score int primary key)")
#insert scores each time
c.execute("insert into Scores values(?)",(score,))
conn.commit()
c.execute("select * from Scores")
# view all scores
print("Your Score History")
print_data()
