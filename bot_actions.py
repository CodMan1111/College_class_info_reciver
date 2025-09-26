import telepot
import certifi
import os

class BotActions:
    def __init__(self,iden,token):
        self.iden = iden
        self.token = token

    def set_ssl_cert_file():
        #Using pythons certifis CA bundle to direct python to the .pem file to verify the SSL certificate when connecting to the telegram api or other websites
        os.environ["SSL_CERT_FILE"] = certifi.where()

    def send_message(self,message,bot):
        bot.sendMessage(self.iden,message)
    
    def check_messages(self,bot):
        return bot.getUpdates()
