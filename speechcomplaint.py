import speech_recognition as sr
import time
from flask_mysqldb import MySQL
import MySQLdb.cursors
import mysql.connector

import re

def recordAudio():
    text=''
    recording = sr.Recognizer()  # initialize recognizer


    with sr.Microphone() as source:  #recording.adjust_for_ambient_noise(source)
        print("Say something:")

        audio = recording.listen(source) # listen to the source
    #text = ""
    
    try:
        text = recording.recognize_google(audio) # use recognizer to convert our audio into text part.
        content = print("You said:" + text.lower())
        
    #print("You said: \n" + recording.recognize_google(audio))
#except Exception as e:
#    print(e)


    except sr.UnknownValueError:
        print("Could not understand audio")


    except sr.RequestError as e:
        print("Could not request results: {0}".format(e))
    return text
       
time.sleep(2)
#speak("say something")
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="complaints"
)

mycursor = mydb.cursor()
text=''
name=''
email=''
cntno=''
adrs=''
depaty=''
cdesc=''
compid=''
print("Welcome to Voice Based Complaints System")
print("1. To Register a Complaint say complaint ")
print("2. To Check Complaint Status say status ")
    
    
while(text == "" or text != 'complaint' or text != 'status'):
    text = recordAudio()
    if(text == 'complaint'):
        text=''
        print('Say Your Name')
        
        while(name == ''):
            name = recordAudio()
        print('Say Your Email')
        
        while(email == ''):
            email = recordAudio()
        print('Say Your Contact No')
        
        while(cntno == ''):
            cntno = recordAudio()
        print('Say Your Address')
        
        while(adrs == ''):
            adrs = recordAudio()
        print('Say Your Department')
        
        while(depaty == ''):
            depaty = recordAudio()
        print('Say Your complaint Description')
        
        while(cdesc == ''):
            cdesc = recordAudio()
        mycursor = mydb.cursor()

        sql = "INSERT INTO complaints (`name`, `phone`, `email`, `address`, `department`, `cdes`) VALUES (%s, %s,%s, %s,%s, %s)"
        val = (name, cntno,email,adrs,depaty,cdesc)
        mycursor.execute(sql, val)

        mydb.commit()
        print("complaint registered")
        break
        
    if(text == "status" ):
        print('Say Your Complaint Id')
        
        while(compid == ''):
            compid = recordAudio()
        mycursor = mydb.cursor()

        sql = "SELECT * FROM complaints where email = %s "
        print("SELECT * FROM complaints where id = %s order by name asc", (compid,))
        mycursor.execute("SELECT * FROM complaints where id = %s order by name asc", (compid,))

        myresult = mycursor.fetchall()

        for x in myresult:
          print(x)
