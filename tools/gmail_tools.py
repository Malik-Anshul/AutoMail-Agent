import base64
import re

def get_recent_emails(service):
    results = service.users().messages().list(userId="me", q="is:unread", maxResults=5).execute()
    messages = results.get('messages', [])
    return messages

def get_email_details(service, msg_id):
    msg = service.users().messages().get(userId="me", id=msg_id, format='full').execute()
    payload = msg['payload']
    headers = payload.get('headers', [])

    subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
    sender = next((h['value'] for h in headers if h['name'] == 'From'), 'No Sender')

    body = ''
    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                body = base64.urlsafe_b64decode(part['body']['data']).decode("utf-8")
                break
    elif 'body' in payload and "data" in payload['body']:
        body = base64.urlsafe_b64decode(payload['body']['data']).decode("utf-8")
    return subject, sender, body


def reply_email(service,reply_text, thread_id, to_email, subject):
    match = re.search(r'<(.+?)>', to_email)
    clean_email = match.group(1) if match else to_email

    message = (
        f"To: {clean_email}\r\n"
        f"Subject: Re: {subject}\r\n"
        f"\r\n"
        f"{reply_text}"
    )

    raw = base64.urlsafe_b64encode(message.encode("utf-8")).decode("utf-8")

    body = {
        'raw': raw,
        'threadId': thread_id
    }
    service.users().messages().send(userId='me', body=body).execute()


def mark_as_read(service, msg_id):

    service.users().messages().modify(
        userId='me',
        id=msg_id,
        body={
            'removeLabelIds': ['UNREAD']
        }
    ).execute()