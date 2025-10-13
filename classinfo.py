import requests
from dataclasses import dataclass
import time
import logging as logger

#Telegram bot
#iden = 7130046808

'''
#Using pythons certifis CA bundle to direct python to the .pem file to verify the SSL certificate when connecting to the telegram api or other websites        
os.environ["SSL_CERT_FILE"] = certifi.where()
token = ''
bot = telepot.Bot(token)
'''
###########################################
#messages = bot.getUpdates()
###########################################

#Header/payload information these are example ones
payload_Id = input("Enter payload id: ") #190943 <-This payload number is for hernond D. This is the id for Du Y -> 190936 

header = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0"
}

end_point = "https://selfservice.quinnipiac.edu/Student/Courses/SectionDetails"

#request to JSON file
def fetch_class_info (url, section_id, header_info):
    payload = {"sectionId": section_id}
    try:
        response =  requests.post(url, headers=header_info, json=payload)
        return response.json()
    except requests.exceptions.ConnectionError:
        logger.error("Connection error")
        return None

def get_name_of_professor(classinfo):
    try:
        name_of_professor = classinfo['InstructorItems'][0]['Name']
        return name_of_professor
    except (KeyError, IndexError, TypeError):
        logger.error("Index error for professor name")
        return None

def get_time_of_class(classinfo):
    try:
        time_of_class = classinfo['TimeLocationItems'][0]['Time']
        return time_of_class
    except (KeyError, IndexError, TypeError):
        logger.error("Time of Class Not Found")
        return None
#This one
def get_location_of_class(classinfo):
    try:
        location_of = classinfo['TimeLocationItems'][0]['Location']
        return location_of
    except (KeyError, IndexError, TypeError):
        logger.error("Location of Class Not Found")
        return None
def name_of_class(classinfo):
    try:
        name_of = classinfo['Title']
        return name_of
    except (KeyError, IndexError, TypeError):
        logger.error("Name of Class Not Found")
        return None
def get_seats_left(classinfo):
    try:
        return int(classinfo['SeatlistAvailable'])
    except (IndexError, KeyError, TypeError):
        logger.error("Seats Left Not Found")
        return None
#Need the get className etc parameters
def class_avaliable(seats):
    if seats <= 0:
        return False
    else:
        return True

#className, timeOfClass, locationOfClass, nameOfProfessor
def send_message_class_open(identi,inf,website_to_register,bot):
    message = f"[*] Class {inf.className} for time period {inf.timeOfClass} at {inf.locationOfClass} with {inf.nameOfProfessor} is available and {inf.seatsLeft} seat left. You can register on: " + website_to_register
    bot.sendMessage(identi,message) #This is the debugger string to find out if class not avaliable -> f"[*] Class {className} for time period {timeOfClass} at {locationOfClass} with {nameOfProfessor} is not available to register yet"

def start_requests(time_interval_requests,bot,iden):
    while True:
        class_info = fetch_class_info(end_point, payload_Id, header)

        name_of_professor = get_name_of_professor(class_info)
        time_of_class = get_time_of_class(class_info)
        location_of_class = get_location_of_class(class_info)
        class_name = name_of_class(class_info)
        seats_left = get_seats_left(class_info)

        information = Info(name_of_professor, time_of_class, location_of_class, class_name, seats_left)
        if class_avaliable(seats_left):
            send_message_class_open(iden, information, link_To_Sign_up,bot)
            break
        time.sleep(time_interval_requests)

link_To_Sign_up = "https://selfservice.quinnipiac.edu/Student/Planning/DegreePlans" #Need to move this to further up might use more then once

@dataclass
class Info:
    nameOfProfessor: str
    timeOfClass: str
    locationOfClass: str
    className: str
    seatsLeft: int
