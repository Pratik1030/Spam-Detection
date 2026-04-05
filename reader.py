import os
from imapclient import IMAPClient
from dotenv import load_dotenv,  find_dotenv
import pyzmail

load_dotenv()
print("ENV FILE LOCATION:", find_dotenv())

HOST = "imap.gmail.com"
USERNAME = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

print("EMAIL:", USERNAME)
print("PASSWORD:", PASSWORD)

def read_latest():
    server = IMAPClient(HOST)

    server.login(USERNAME,PASSWORD)
    server.select_folder("INBOX")

    messages = server.search()

    if len(messages) == 0:
        server.logout()
        return None,None
    else:
        last_uid = messages[-1]
        raw_text_content = server.fetch([last_uid],["BODY[]"])
        text_content = pyzmail.PyzMessage.factory(
        raw_text_content[last_uid][b"BODY[]"]
        )
        subject = text_content.get_subject()
        body = text_content.text_part.get_payload().decode(
        text_content.text_part.charset
        )
    server.logout()
    
    return subject,body

subject , body = read_latest()