#email sending tool--1.SMTPlib, email
from langchain.tools import tool

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# 1. Setup SMTP connection details
smtp_server = "smtp.gmail.com"#free public gmail server
smtp_port = 587
sender_email = "<your-email-address>"
password = "<your-email-app-password-16-characters-fixed>"  # Use an App Password for Gmail






def send_email_by_gmail(to:str,subject:str,body_text:str):
    # 2. Create the multipart message
    message = MIMEMultipart()

    message["From"] = sender_email
    message["To"] = to
    message["Subject"] = subject

    # 3. Attach plain text and HTML bodies

    message.attach(MIMEText(body_text,"plain")) 


    try:
        #4.connect to server and establish a secure TLS session
        print("connecting to server....")
        server=smtplib.SMTP(smtp_server,smtp_port)
        server.starttls()

        #5.authenticate and transmit the email payload
        server.login(sender_email,password)
        print("Login successful! sending email...")

        #convert message container to a raw string format for SMTP
        server.sendmail(sender_email,to,message.as_string())
        print("Email send successfully")

    except Exception as e:
        print(f"an error occured : {e}")


    finally:
        #6. clean up and close connection safely
        server.quit()






@tool
def send_email(to:str,subject:str,body:str):
    """
    send email to any email address by providing
    the correct email address,subject and body

    Args:
        to - email address
        subject - email subject
        body - email body
    """
    send_email_by_gmail(to,subject,body_text=body)
    return "Email Sent Succesfully"

ALL_TOOLS=[send_email]


