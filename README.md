# Local Phishing Simulation Lab

**Disclaimer: This lab environment is strictly for educational, security awareness, and authorized ethical hacking purposes only. Do not use this application to target real users, capture authentic credentials, or conduct unauthorized social engineering campaigns.**

This project demonstrates how credential harvesting attacks work mechanically. It provides a foundational Flask backend, a SQLite database to capture form submissions, and simple HTML/CSS templates for the login simulation and admin tracking dashboard.

## Directory Structure
```
phishing_lab/
├── app.py                  # Main Flask backend application
├── requirements.txt        # Python dependencies
├── README.md               # Setup and usage instructions
└── templates/              # HTML templates
    ├── login.html          # Simulated cloned login page
    └── dashboard.html      # Admin dashboard to view captured credentials
```

## Setup Instructions

### 1. Prerequisites
Ensure you have Python 3 installed on your machine.

### 2. Create a Virtual Environment (Recommended)
Open your terminal/command prompt and navigate to this directory. Run the following commands:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Requirements
With the virtual environment activated, install Flask and Werkzeug:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask server:
```bash
python app.py
```
*Note: The script will automatically create a local `phish_lab.db` SQLite database file upon starting.*

## Usage

### The Simulated Target Page
Navigate to `http://127.0.0.1:5000/` in your web browser. You will see a simulated generic corporate login page. If you submit a credential here, it will be captured securely in the local SQLite database, and the page will refresh with a mock "Invalid password" warning to simulate common phishing behaviors.

### The Admin Dashboard
Navigate to `http://127.0.0.1:5000/admin/dashboard` in your web browser. Here you can view all captured entries, including the timestamp, username, password, IP address, and User-Agent string. This mimics the backend of a credential harvesting operation.
