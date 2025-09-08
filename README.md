\# Viva-Ready Menu-Based Streamlit App



Single-file Streamlit dashboard prepared for viva/demo. It keeps the original modules but is stabilized and demo-safe.



\## Setup (recommended)

1\. Clone this folder or copy files.

2\. Create virtual environment:

&nbsp;  python -m venv venv

&nbsp;  source venv/bin/activate   # Linux/Mac

&nbsp;  venv\\Scripts\\activate      # Windows

3\. Install requirements:

&nbsp;  pip install -r requirements.txt

4\. Create `.env` file (optional for live APIs) using `.env.example` as template:

&nbsp;  TWILIO\_SID=...

&nbsp;  TWILIO\_AUTH\_TOKEN=...

&nbsp;  TWILIO\_FROM=...

&nbsp;  OPENAI\_API\_KEY=...

&nbsp;  GEMINI\_API\_KEY=...

&nbsp;  EMAIL\_SENDER=...

&nbsp;  EMAIL\_PASSWORD=...



\## Run

streamlit run app.py



\## Demo Mode

If you don't want to input credentials during viva, enable \*\*Demo Mode\*\* checkbox in the left sidebar — the app will simulate outputs instead of calling external APIs.



\## Notes

\- For Twilio SMS/WhatsApp/calls, ensure you have proper Twilio credentials and allowed destination numbers.

\- For Gmail SMTP, use App Password (not normal password) if 2FA is enabled.

\- Use Demo Mode during offline or security-sensitive demos.





# internship_project_dashboard
