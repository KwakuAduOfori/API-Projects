# Dependencies
import smtplib
import datetime as dt
import random
import requests
import requests_cache
from google import genai
from dotenv import load_dotenv
import os
import json
load_dotenv()



#Important Information
email=os.getenv("EMAIL")
password=os.getenv("PASSWORD")
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive"
}
recipients_english=json.loads(os.getenv("recipients_english"))
recipients_french=json.loads(os.getenv("recipients_french"))
# Getting info from the quotes API
motivational=requests.get("https://zenquotes.io/api/random", headers=headers)
information=motivational.json()[0]
quote=information["q"]
author=information["a"]

#Using Gemini to translate quote to french
def translate_text(text_to_translate, target_language):
    client=genai.Client(api_key=os.getenv("genai_api_key")
)
    prompt=(f"Translate with exactness {text_to_translate} to {target_language}"
            "Return me the exact text which best resonates with the language only"
            "I dont want any options, just return the translation only"
            "Dont even talk of anything else just do the translation exactly!"
        )
    response=client.models.generate_content(
         model="gemini-3.1-flash-lite",
         contents=prompt
     )
    return response.text.strip()

#Sending email message with html text format
def email_message(recipients,quote,Quote_of_Day,subject):
    message = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: white; padding: 40px;">

        <!-- This div acts as your "Card" -->
        <div style="max-width: 1000px; margin: auto; background-color:beige  ; padding: 30px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">

            <h2 style="color: #333; text-align: center; border-bottom: 2px solid #333; padding-bottom: 10px;">
                <u>{Quote_of_Day}</u>
            </h2>

            <p style="font-size: 28px; color: #444; line-height: 0.8; text-align: center; font-style: italic;">
                <b>"{quote}"</b>
            </p>

            <p style="text-align: right; color: #888; font-size: 16px; margin-top: 20px;">
                ~ {author}
            </p>

        </div>
    </body>
    </html>
    """
    email_content = f"Subject:{subject}\nContent-Type: text/html\n\n{message}"
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=email, password=password)
        connection.sendmail(from_addr=email, to_addrs=recipients,msg=email_content.encode("utf-8"))

# French information
french_text=translate_text(quote,"french")
french_quote_of_day="La Citation du Jour"
french_motivational_subject="Citation de Motivation Quotidienne"

# English Information
english_quote_of_day="Quote of the Day"
english_subject="Daily Motivational Quote"

#French message sent to those in french_recipients
email_message(recipients_french,french_text,french_quote_of_day,french_motivational_subject)

#English message sent to those in english_recipients
email_message(recipients_english,quote, english_quote_of_day,english_subject)
