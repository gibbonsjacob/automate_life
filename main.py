import os 
from dotenv import load_dotenv
from twilio.rest import Client


def twilio_test():
    load_dotenv()
    sid = os.getenv('twilio_account_sid')
    token = os.getenv('twilio_auth_token')
    
    
    client = Client(sid, token)
    message = client.messages.create(
    messaging_service_sid='MG11f816392f144a142a850bc374da8ccc',
    body='Ahoy 👋',
    to='+13177266630'
    )
    print(message.sid)


def main():
    twilio_test()

if __name__ == "__main__":
    main()
