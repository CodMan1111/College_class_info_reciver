import classinfo
import os
import telepot
import certifi
from bot_actions import BotActions


time_interval = 5

#Telegram bot
iden = 7130046808

token = '' #For security purposes should be set to an enviroment varaible 
bot = telepot.Bot(token)

if __name__ == "__main__":
    BotActions.set_ssl_cert_file()
    classinfo.start_requests(time_interval)
