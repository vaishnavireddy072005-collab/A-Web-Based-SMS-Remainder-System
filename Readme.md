# CSV-to-SMS Demo

A simple demo to upload a CSV and send personalized SMS messages using Twilio and Flask.
Designed for short presentations—secure, quick, and minimal setup.

---

## Features

* Upload CSV via web interface
* Validate Name, Mobile Number, and Message fields
* Send personalized SMS messages through Twilio
* Uses .env for secure credentials
* Works on Windows and Mac

---

## CSV Format

The CSV file should contain the following columns:

| Column Name   | Example                                       |
| ------------- | --------------------------------------------- |
| Name          | name                                          |
| Mobile Number | number                                        |
| Message       | your salary is going to be credited on date.  |

Example row:

Vaishnavi,6305257681,Your salary is going to be credited tomorrow, Rs 48400.

---

## Setup

### 1. Clone the repository

```
git clone <repo_url>
cd <project_folder>
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Create .env

```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_real_auth_token
TWILIO_FROM_NUMBER=+16626768846
```

---

## Running the Demo

### Windows

Double-click run_demo.bat or run:

```
run_demo.bat
```

### Mac

Make the shell script executable:

```
chmod +x run_demo.sh
./run_demo.sh
```

The Flask app will start at [http://127.0.0.1:5000](http://127.0.0.1:5000).

---

## Usage

1. Open the web page in your browser.
2. Upload your CSV file.
3. Click Upload & Send.
4. Results (sent/skipped messages) will be displayed in the browser.

---

## Notes

* Twilio trial accounts:

  * Can only send messages to verified numbers
  * Messages are prefixed with “Sent from your Twilio trial account”
* Indian numbers may require DLT registration for production use
* The .env file should never be shared or committed to version control

---

## License

This project is for demo purposes only.
