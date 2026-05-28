from tools.gmail_tools import get_email_details, get_recent_emails, reply_email, mark_as_read
from Gmail.quickstart import authenticate_gmail
from LLM.agent import call_llm
from LLM.prompts import mail_prompt

services = authenticate_gmail()

unread_mails = get_recent_emails(services)
if not unread_mails:
    print("No unread email found")
else:
    for email in unread_mails:
        msg_id = email["id"]
        subject, sender, body = get_email_details(services, msg_id)

        print("Processing email")

        email_context = f"""FROM: {sender} SUBJECT: {subject} EMAIL BODY: {body}"""

        reply_txt = call_llm(mail_prompt, email_context)

        if reply_txt.strip() == "NO_REPLY_NEEDED":
            print("Skipping automated email")
            mark_as_read(services, msg_id)
            continue

        print("\nGenerated Reply:\n")
        print(reply_txt)

        approve = input("Send reply? y/n: ")

        if approve.strip().lower() == "y":
            reply_email(services, reply_txt, email.get('threadId', ''), sender, subject)
            print("reply is sent")
            mark_as_read(services, msg_id)
        else:
            print("Reply skipped by user")

