# 📧 Gmail to Google Sheets Automation

Author: Yoga Dharshan

---

## 📖 Project Overview

This project is a Python automation system that connects to the Gmail API and Google Sheets API.  
The system reads real unread emails from a Gmail inbox and automatically logs them into a Google Sheet.

Each qualifying email is appended as a new row in Google Sheets with the following fields:

“HTML emails are converted to clean plain text using Python’s HTMLParser to improve readability in Google Sheets.”

| Column  | Description |
|---------|-------------|
| From    | Sender email address |
| Subject | Email subject |
| Date    | Date and time received |
| Content | Email body (plain text) |

After processing, emails are marked as read and will not be processed again.

---

## 🎯 Objectives

- Authenticate securely using OAuth 2.0  
- Read unread emails from Gmail Inbox  
- Extract sender, subject, timestamp, and body  
- Append data into Google Sheets  
- Prevent duplicate entries  
- Persist state across executions  

---

## 🏗️ High-Level Architecture

+------------------+
| Gmail Inbox |
| (Unread Emails) |
+--------+---------+
|
| Gmail API (OAuth 2.0)
|
+--------v---------+
| Python Program |
| - gmail_service |
| - email_parser |
| - state_manager |
| - sheets_service|
+--------+---------+
|
| Google Sheets API
|
+--------v---------+
| Google Sheet |
| (Email Records) |
+------------------+


---

## 📂 Project Structure

gmail-to-sheets/
├── src/
│ ├── gmail_service.py
│ ├── sheets_service.py
│ ├── email_parser.py
│ ├── state_manager.py
│ └── main.py
├── credentials/
│ └── credentials.json (DO NOT COMMIT)
├── proof/
├── .gitignore
├── requirements.txt
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

git clone <your-repository-url>
cd gmail-to-sheets


---

⚠️ Note:
This project uses OAuth authentication.
Testers must create their own Google Cloud credentials and replace credentials.json before running the application.


### 2️⃣ Create Virtual Environment

python -m venv venv

makefile
Copy code

Activate:

Windows:
venv\Scripts\activate


Linux / Mac:
source venv/bin/activate


---

### 3️⃣ Install Dependencies

pip install -r requirements.txt


---

### 4️⃣ Google Cloud Configuration

- Create a Google Cloud project  
- Enable:
  - Gmail API  
  - Google Sheets API  
- Configure OAuth Consent Screen (External)  
- Create OAuth Client ID (Desktop Application)  
- Download `credentials.json`  
- Place it inside:

credentials/credentials.json


---

### 5️⃣ Run the Application

python src/main.py


On first run:
- Browser opens for Google authorization  
- Allow Gmail and Sheets permissions  

---

## 🔐 OAuth Flow Used

The application uses OAuth 2.0 Installed App flow.

Steps:
1. User runs the script.
2. Browser opens for Google login and consent.
3. Google grants access token and refresh token.
4. Tokens are stored locally in `token.json`.
5. Subsequent runs reuse the token automatically without re-authentication.

This ensures secure access without storing passwords.

---

## 🚫 Duplicate Prevention Logic

Duplicates are prevented using two layers:

### ✔ Layer 1 – Mark as Read
- After processing, each email has the `UNREAD` label removed.
- Next executions only fetch unread emails.

### ✔ Layer 2 – State File
- A local file `state.json` stores processed message IDs.
- Before processing any email, the script checks whether the ID already exists.

This guarantees no duplicate rows even if the script is re-run.

---

## 💾 State Persistence Method

The system uses a lightweight JSON file:

state.json

makefile
Copy code

Example:
{
"processed_ids": ["18c91ab23", "18c91ab24"]
}



### Why this approach?

- Simple and lightweight  
- No database required  
- Fast lookup  
- Easy debugging  
- Persistent across runs  

---

## 🔐 Security Practices

The following files are excluded using `.gitignore`:

- credentials/
- token.json
- state.json
- venv/
- __pycache__/

This prevents accidental exposure of secrets.

---

## 🧩 Challenges Faced

### Problem
Initial OAuth token had only Gmail permission and failed while writing to Google Sheets.

### Solution
The old token was deleted and re-generated with combined Gmail and Sheets scopes.

---

## 🚧 Limitations

- Only plain text email bodies are parsed.(But I have added a feature for conversion of HTML elements)
- Attachments are not supported.
- Large inboxes may increase execution time.
- Pagination handling is minimal.
- Designed for single-user automation.

---

## 📸 Proof of Execution

The `/proof` folder contains:

- Screenshot of Gmail inbox  
- Screenshot of populated Google Sheet  
- OAuth consent screen screenshot  
- Screen recording explaining project flow  

---


## ▶️ How to Run Again

python src/main.py

vbnet

New unread emails will automatically append to the sheet.