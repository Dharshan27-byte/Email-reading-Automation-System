from gmail_service import get_gmail_service
from email_parser import get_header, extract_body
from state_manager import load_state, save_state, is_processed, mark_processed
from sheets_service import append_row

QUERY = "label:INBOX is:unread"

def main():
    service = get_gmail_service()
    state = load_state()

    results = service.users().messages().list(
        userId='me',
        q=QUERY
    ).execute()

    messages = results.get('messages', [])
    print(f"Unread emails found: {len(messages)}\n")

    processed_count = 0

    for msg in messages[:5]:
        msg_id = msg['id']

        if is_processed(state, msg_id):
            continue

        message = service.users().messages().get(
            userId='me',
            id=msg_id,
            format='full'
        ).execute()

        headers = message['payload']['headers']
        from_email = get_header(headers, "From")
        subject = get_header(headers, "Subject")
        date = get_header(headers, "Date")
        body = extract_body(message['payload'])

        append_row([
            from_email,
            subject,
            date,
            body
        ])

        service.users().messages().modify(
            userId='me',
            id=msg_id,
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()

        mark_processed(state, msg_id)
        processed_count += 1

        print("Saved to sheet:", subject)

    save_state(state)
    print(f"\nProcessed {processed_count} new emails.")

if __name__ == "__main__":
    main()
