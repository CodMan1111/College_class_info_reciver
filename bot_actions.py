import telepot
import certifi
import os

class BotActions:
    def __init__(self,iden,token):
        self.iden = iden
        self.token = token

    def set_ssl_cert_file():
        #certifi is being used here to get the root certificate to trust the openssl certificate from the telegram webiste to access api
        os.environ["SSL_CERT_FILE"] = certifi.where()

    def send_message(self,message,bot):
        bot.sendMessage(self.iden,message)
    
    def check_messages(self,bot):
        return bot.getUpdates()
