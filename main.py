import classinfo
import telepot
import os
time_interval = 5

#Telegram bot
iden = 7130046808

token = os.getenv('TELEGRAMTOKEN') #For security purposes should be set to an enviroment varaible 
bot = telepot.Bot(token)

if __name__ == "__main__":
    classinfo.start_requests(time_interval,bot,iden)