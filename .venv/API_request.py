import requests
from datetime import datetime
import smtplib
import time

#Test Latitudes and Longitudes
LAT=27.592011
LNG=-16.624013

def truth_checker():
    if LAT-5<=latitude<=LAT+5 and LNG-5<=longitude<=LNG-5:
        if current_hour > sunset or current_hour < sunrise:
            return True
    return False

my_email=os.getenv("EMAIL")
my_password=os.getenv("PASSWORD")
while True:

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()["iss_position"]
    latitude = float(data["latitude"])
    longitude = float(data["longitude"])

    parameters = {
        "lat": LAT,
        "lng": LNG,
        "formatted": 0
    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    information = response.json()
    sunrise = int(information["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(information["results"]["sunset"].split("T")[1].split(":")[0])
    current_date = datetime.now()
    current_hour = current_date.hour
    print(f"myLat:{latitude},myLng:{longitude}")
    if truth_checker():
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=my_password)
            connection.sendmail(from_addr=my_email, to_addrs=my_email,
                                msg="Subject:Look Up\n\nThe International Space Station is near your area\nGo out and look up!!")
    time.sleep(60)