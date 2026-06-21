import datetime as dt
import os
import pandas as pd
import random
import smtplib
from dotenv import load_dotenv
load_dotenv()
def file_template_selector(index):
    with open(f"letter_templates/{letter_choice}","r") as named:
        name=named.read()

    for i in name:
        replaced_name=name.replace("[NAME]",birthdays[index]["name"])
    return replaced_name

def message_sending(index,message):
    with smtplib.SMTP("smtp.gmail.com", 587) as connections:
        connections.starttls()
        connections.login(my_email, my_password)
        connections.sendmail(to_addrs=[my_email]  ,from_addr=my_email,msg=f"Subject:WELFARE CHECK\n\n{message}")


#Getting current date and time
current_date=dt.datetime.now()
current_month=current_date.month
current_day=current_date.day

#Code for the randomization of a letter template
letter_template=["letter_1.txt","letter_2.txt","letter_3.txt"]
letter_choice=random.choice(letter_template)

#Retrieving file information into a list of dictionaries
birthdays=pd.read_csv('birthdays.csv')
birthdays=birthdays.to_dict("records")

#My login credentials
my_email=os.environ.get("EMAIL")
my_password=os.environ.get("PASSWORD")

#Main logic for checking dates match
for index in range(len(birthdays)):
    if birthdays[index]["month"]==current_month and birthdays[index]["day"]==current_day:
        message=file_template_selector(index)
        message_sending(index,message)



