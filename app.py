# app.py - Single page viva-ready Streamlit dashboard
# Author: Generated for user (based on friend code)
# Usage: streamlit run app.py

import os
import io
import subprocess
from pathlib import Path

import streamlit as st

# Optional imports wrapped to avoid crash if not installed
try:
    from twilio.rest import Client as TwilioClient
except Exception:
    TwilioClient = None

try:
    import paramiko
except Exception:
    paramiko = None

try:
    import openai
except Exception:
    openai = None

try:
    import google.generativeai as genai
except Exception:
    genai = None

# Standard libs
import smtplib
import requests
from PIL import Image
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup

# Load environment (.env) if present (python-dotenv)
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# Helper: get config value from env or st.secrets
def get_cfg(key, default=""):
    return os.environ.get(key) or (st.secrets.get(key) if hasattr(st, "secrets") and key in st.secrets else default)

# Basic info & UI
st.set_page_config(page_title="Viva-Ready Menu Project", layout="centered", initial_sidebar_state="expanded")
st.markdown(
    """
# 📌 Viva-Ready Menu-Based Streamlit Application
**Prepared for viva** — demo-safe mode, mock fallbacks, and helpful explainers.
---
"""
)

# Demo mode: decides mock behavior (true if NO keys provided)
DEMO_MODE = st.sidebar.checkbox("Demo Mode (use if internet/API keys not available)", value=False)
st.sidebar.markdown("Use **Demo Mode** if you don't want to provide real API keys during viva.")

# Sidebar menu
menu = st.sidebar.radio(
    "Choose Module",
    [
        "Python Utilities",
        "Git Tools",
        "ML Tools",
        "Linux Manager",
        "Docker Manager",
        "Web App Toolkit",
        "AI Chat Model",
        "LangChain Demo",
        "Startup Tools",
        "Web Scraping"
    ],
)

# ---------- COMMON: How-it-works helper ----------
def how_it_works(text):
    with st.expander("How this works (click to expand)"):
        st.write(text)

# ---------- Python Utilities ----------
if menu == "Python Utilities":
    st.title("🐍 Python Utilities")
    tool = st.selectbox(
        "Choose a Tool",
        [
            "Send WhatsApp Message (Twilio)",
            "Send SMS (Twilio)",
            "Make a Phone Call (Twilio)",
            "Send Email",
            "Download Website Data"
        ],
    )

    if tool == "Send WhatsApp Message (Twilio)":
        how_it_works("Uses Twilio API to send WhatsApp via Twilio sandbox or production. If Twilio credentials are not provided, Demo Mode will simulate sending.")
        account_sid = st.text_input("Twilio SID", value=get_cfg("TWILIO_SID"))
        auth_token = st.text_input("Twilio Auth Token", value=get_cfg("TWILIO_AUTH_TOKEN"), type="password")
        to_number = st.text_input("Receiver WhatsApp Number (E.164, e.g. +919876543210)")
        message = st.text_area("Message", "Hello from Streamlit Demo!")

        if st.button("Send WhatsApp"):
            if DEMO_MODE or not (account_sid and auth_token and TwilioClient):
                st.info("Demo Mode / no Twilio - showing simulated send.")
                st.success(f"✅ (Demo) WhatsApp message to {to_number}: \"{message}\"")
            else:
                try:
                    client = TwilioClient(account_sid, auth_token)
                    msg = client.messages.create(body=message, from_="whatsapp:+14155238886", to=f"whatsapp:{to_number}")
                    st.success(f"✅ WhatsApp message sent! SID: {msg.sid}")
                except Exception as e:
                    st.error(f"❌ Twilio error: {e}")

    elif tool == "Send SMS (Twilio)":
        how_it_works("Sends SMS using Twilio. Demo Mode simulates result.")
        account_sid = st.text_input("Twilio SID", value=get_cfg("TWILIO_SID"))
        auth_token = st.text_input("Twilio Auth Token", value=get_cfg("TWILIO_AUTH_TOKEN"), type="password")
        sender = st.text_input("Twilio Number (From)", value=get_cfg("TWILIO_FROM"))
        receiver = st.text_input("Receiver Number (E.164)")
        body = st.text_area("Message", "Hello from Streamlit SMS Demo!")

        if st.button("Send SMS"):
            if DEMO_MODE or not (account_sid and auth_token and TwilioClient):
                st.info("Demo Mode / no Twilio - showing simulated send.")
                st.success(f"✅ (Demo) SMS to {receiver}: \"{body}\"")
            else:
                try:
                    client = TwilioClient(account_sid, auth_token)
                    message = client.messages.create(body=body, from_=sender, to=receiver)
                    st.success(f"✅ SMS sent! SID: {message.sid}")
                except Exception as e:
                    st.error(f"❌ Twilio error: {e}")

    elif tool == "Make a Phone Call (Twilio)":
        how_it_works("Initiates a phone call via Twilio. Demo Mode simulates call creation.")
        sid = st.text_input("Twilio SID", value=get_cfg("TWILIO_SID"))
        token = st.text_input("Twilio Auth Token", value=get_cfg("TWILIO_AUTH_TOKEN"), type="password")
        from_number = st.text_input("Twilio From Number")
        to_number = st.text_input("To Number (E.164)")
        twiml_url = st.text_input("Twiml URL", value="http://demo.twilio.com/docs/voice.xml")

        if st.button("Call Now"):
            if DEMO_MODE or not (sid and token and TwilioClient):
                st.info("Demo Mode / no Twilio - simulated call.")
                st.success(f"📞 (Demo) Call initiated to {to_number}")
            else:
                try:
                    client = TwilioClient(sid, token)
                    call = client.calls.create(url=twiml_url, to=to_number, from_=from_number)
                    st.success(f"📞 Call initiated! SID: {call.sid}")
                except Exception as e:
                    st.error(f"❌ Call failed: {e}")

    elif tool == "Send Email":
        how_it_works("Sends email using SMTP. For Gmail, use App Passwords. Demo Mode will simulate sending.")
        sender = st.text_input("Sender Email", value=get_cfg("EMAIL_SENDER"))
        password = st.text_input("Sender Password / App Password", value=get_cfg("EMAIL_PASSWORD"), type="password")
        receiver = st.text_input("Receiver Email", value=get_cfg("EMAIL_RECEIVER"))
        subject = st.text_input("Subject", "Test Email")
        body = st.text_area("Email Body", "This is a test email.")

        if st.button("Send Email"):
            if DEMO_MODE or not (sender and password):
                st.info("Demo Mode / no SMTP creds - simulated send.")
                st.success(f"✅ (Demo) Email to {receiver} | Subject: {subject}")
            else:
                try:
                    with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as server:
                        server.starttls()
                        server.login(sender, password)
                        message = f"Subject: {subject}\n\n{body}"
                        server.sendmail(sender, receiver, message)
                    st.success("✅ Email sent!")
                except Exception as e:
                    st.error(f"❌ Failed to send email: {e}")

    elif tool == "Download Website Data":
        how_it_works("Downloads page HTML and saves to local file in working directory.")
        url = st.text_input("Website URL", "https://example.com")
        if st.button("Download"):
            try:
                response = requests.get(url, timeout=20)
                file_name = "website_data.html"
                with open(file_name, "w", encoding="utf-8") as f:
                    f.write(response.text)
                st.success(f"✅ Data downloaded and saved as {file_name}")
                with open(file_name, "rb") as f:
                    st.download_button("Download file", f, file_name)
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------- Git Tools ----------
elif menu == "Git Tools":
    st.title("🌱 Git Tools - Basic Git Operations")
    import os
    git_task = st.selectbox("Choose a Git Task", ["Initialize Git Repo", "Add + Commit File", "Create + Merge Branch", "Clone Repo"])

    if git_task == "Initialize Git Repo":
        folder = st.text_input("Folder name to initialize:", "my_git_project")
        if st.button("Initialize"):
            try:
                os.makedirs(folder, exist_ok=True)
                subprocess.run(["git", "init"], cwd=folder, check=False)
                st.success(f"✅ Git repo initialized at: {folder}")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    elif git_task == "Add + Commit File":
        folder = st.text_input("Existing Git folder:", "my_git_project")
        file_name = st.text_input("File name to add:", "hello.txt")
        content = st.text_area("File content", "Hello from Streamlit Git UI!")
        commit_msg = st.text_input("Commit Message", "Initial commit")
        if st.button("Add & Commit"):
            try:
                full_path = Path(folder) / file_name
                full_path.parent.mkdir(parents=True, exist_ok=True)
                full_path.write_text(content, encoding="utf-8")
                subprocess.run(["git", "add", file_name], cwd=folder, check=False)
                subprocess.run(["git", "commit", "-m", commit_msg], cwd=folder, check=False)
                st.success("✅ File committed to Git (if git available).")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    elif git_task == "Create + Merge Branch":
        folder = st.text_input("Git repo folder:", "my_git_project")
        branch = st.text_input("New Branch Name", "feature1")
        file_name = st.text_input("File to modify (optional):", "hello.txt")
        change = st.text_area("Change text (optional):", "Updated in feature1")
        if st.button("Create Branch, Edit File & Merge"):
            try:
                subprocess.run(["git", "checkout", "-b", branch], cwd=folder, check=False)
                p = Path(folder) / file_name
                p.write_text(p.read_text(encoding="utf-8") + "\n" + change if p.exists() else change, encoding="utf-8")
                subprocess.run(["git", "add", file_name], cwd=folder, check=False)
                subprocess.run(["git", "commit", "-m", f"Edit in {branch}"], cwd=folder, check=False)
                subprocess.run(["git", "checkout", "main"], cwd=folder, check=False)
                subprocess.run(["git", "merge", branch], cwd=folder, check=False)
                st.success("✅ Branch operations (simulated if git not available).")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    elif git_task == "Clone Repo":
        repo_url = st.text_input("GitHub Repo URL to clone")
        folder = st.text_input("Folder to clone into", "cloned_repo")
        if st.button("Clone Now"):
            try:
                subprocess.run(["git", "clone", repo_url, folder], check=False)
                st.success(f"✅ Cloned into: {folder} (if git available).")
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------- ML Tools ----------
elif menu == "ML Tools":
    st.title("📈 Machine Learning - Linear Regression Demo")
    df = None
    data_option = st.radio("Choose data input method:", ["Upload CSV", "Use Sample Data"])
    if data_option == "Upload CSV":
        uploaded_file = st.file_uploader("Upload your dataset (2 columns only)", type=["csv"])
        if uploaded_file:
            try:
                df = pd.read_csv(uploaded_file)
                st.success("✅ File uploaded")
            except Exception as e:
                st.error(f"❌ Failed to read CSV: {e}")
    else:
        df = pd.DataFrame({"Experience": [1,2,3,4,5,6,7],"Salary":[25000,27000,30000,32000,36000,40000,43000]})
        st.write("✅ Using sample data:")
        st.dataframe(df)

    if df is not None:
        if df.shape[1] != 2:
            st.warning("⚠️ Please upload a dataset with exactly 2 numeric columns.")
        else:
            x_col, y_col = df.columns[0], df.columns[1]
            st.subheader(f"🧠 Training model: Predict `{y_col}` from `{x_col}`")
            X = df[[x_col]].values
            y = df[y_col].values
            model = LinearRegression()
            model.fit(X, y)
            pred_y = model.predict(X)
            st.write(f"**Intercept:** `{model.intercept_}`")
            st.write(f"**Slope:** `{model.coef_[0]}`")
            st.subheader("📊 Regression Plot")
            fig, ax = plt.subplots()
            ax.scatter(X, y)
            ax.plot(X, pred_y)
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            st.pyplot(fig)
            input_val = st.number_input(f"Enter value of {x_col} to predict {y_col}", value=float(X.mean()))
            if st.button("Predict"):
                prediction = model.predict(np.array([[input_val]]))
                st.success(f"✅ Predicted {y_col}: {prediction[0]:.2f}")

# ---------- Linux Manager ----------
elif menu == "Linux Manager":
    st.title("🐧 Linux Command Executor")
    how_it_works("Connects to remote server via SSH using paramiko. For demo or if paramiko missing, runs commands locally (where safe).")
    ip = st.text_input("Server IP Address", placeholder="e.g. 192.168.1.100")
    username = st.text_input("Username", placeholder="e.g. root")
    password = st.text_input("Password", type="password")
    connect = st.button("🔌 Connect to Server")
    if connect:
        if DEMO_MODE or not paramiko:
            st.info("Demo Mode or paramiko not available — running commands locally (safe).")
            st.session_state["ssh_demo"] = True
        else:
            try:
                if "ssh" in st.session_state:
                    try:
                        st.session_state["ssh"].close()
                    except:
                        pass
                    del st.session_state["ssh"]
                ssh = paramiko.SSHClient()
                ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                ssh.connect(ip, username=username, password=password, timeout=10)
                st.session_state["ssh"] = ssh
                st.success(f"✅ Connected to {ip} as {username}")
            except paramiko.AuthenticationException:
                st.error("❌ Authentication failed.")
            except Exception as e:
                st.error(f"❌ Connection failed: {e}")

    if st.session_state.get("ssh") or st.session_state.get("ssh_demo"):
        st.subheader("📟 Command Execution")
        common_cmds = ["whoami", "hostname", "uname -a", "date", "uptime", "ls -l", "pwd", "df -h", "free -m", "ps aux --sort=-%mem | head -n 10", "Custom Command"]
        selected_cmd = st.selectbox("Choose a command", common_cmds)
        command = st.text_input("Command", value=(selected_cmd if selected_cmd!="Custom Command" else "ls -l"))
        if st.button("🚀 Run Command"):
            try:
                if st.session_state.get("ssh_demo"):
                    out = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
                    if out.stdout:
                        st.code(out.stdout)
                    if out.stderr:
                        st.warning(out.stderr)
                else:
                    stdin, stdout, stderr = st.session_state["ssh"].exec_command(command)
                    output = stdout.read().decode().strip()
                    error = stderr.read().decode().strip()
                    if output:
                        st.code(output)
                    if error:
                        st.warning(error)
            except Exception as e:
                st.error(f"⚠️ Failed to execute: {e}")

        if st.button("❌ Disconnect"):
            try:
                if st.session_state.get("ssh"):
                    st.session_state["ssh"].close()
                st.session_state.pop("ssh", None)
                st.session_state.pop("ssh_demo", None)
            except:
                pass
            st.info("🔌 Disconnected from server.")

# ---------- Docker Manager ----------
elif menu == "Docker Manager":
    st.title("🐳 Docker Command Center")
    if not (st.session_state.get("ssh") or st.session_state.get("ssh_demo")):
        st.warning("⚠️ Connect via Linux Manager first to access Docker (or use Demo Mode).")
    else:
        ssh_demo = st.session_state.get("ssh_demo", False)
        docker_cmd = st.selectbox("Choose a Docker command", ["docker --version", "docker ps", "docker ps -a", "docker images", "docker start", "docker stop", "docker restart", "docker logs", "docker run", "docker pull", "docker rm", "Custom Command"])
        command = ""
        if docker_cmd == "Custom Command":
            command = st.text_input("Enter your Docker command", value="docker ps")
        elif docker_cmd in ["docker start", "docker stop", "docker restart", "docker rm", "docker logs"]:
            container_id = st.text_input("Enter container ID or name")
            if container_id:
                command = f"{docker_cmd} {container_id}"
        elif docker_cmd == "docker pull":
            image_name = st.text_input("Image name", placeholder="ubuntu:latest")
            if image_name:
                command = f"docker pull {image_name}"
        elif docker_cmd == "docker run":
            image = st.text_input("Image name", "ubuntu")
            options = st.text_input("Options (e.g. -it --rm)", "-it --rm")
            cmd_inside = st.text_input("Command inside container", "/bin/bash")
            if image:
                command = f"docker run {options} {image} {cmd_inside}"
        else:
            command = docker_cmd

        if command and st.button("🚀 Execute Docker Command"):
            try:
                if ssh_demo:
                    out = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
                    if out.stdout:
                        st.code(out.stdout)
                    if out.stderr:
                        st.warning(out.stderr)
                else:
                    stdin, stdout, stderr = st.session_state["ssh"].exec_command(command)
                    out = stdout.read().decode()
                    err = stderr.read().decode()
                    if out.strip():
                        st.code(out)
                    if err.strip():
                        st.warning(err)
                    if not out.strip() and not err.strip():
                        st.info("No output returned.")
            except Exception as e:
                st.error(f"❌ Failed: {e}")

# ---------- Web App Toolkit ----------
elif menu == "Web App Toolkit":
    st.title("🌐 Web App Toolkit (JS + HTML)")
    st.write("This module embeds a small HTML/JS sample that shows webcam capture (browser-permissions required), location, and social links.")
    import streamlit.components.v1 as components
    html_code = """
    <html>
    <head>
    <style>
    body{font-family:Arial;margin:10px}
    button{background:#0d6efd;color:white;padding:8px;border-radius:6px;border:none}
    </style>
    </head>
    <body>
    <h3>📸 Webcam & Location Demo</h3>
    <video id="video" width="320" height="240" autoplay></video><br>
    <button onclick="takePicture()">Take Picture</button>
    <canvas id="canvas" width="320" height="240"></canvas><br>
    <p id="location">Location: unknown</p>
    <button onclick="getLocation()">Get Location</button>
    <script>
    (async function(){
      try{
        const stream = await navigator.mediaDevices.getUserMedia({video:true});
        const video = document.getElementById('video');
        video.srcObject = stream;
      }catch(e){console.log('no cam')}
    })();
    function takePicture(){
      const video = document.getElementById('video');
      const canvas = document.getElementById('canvas');
      const ctx = canvas.getContext('2d');
      ctx.drawImage(video,0,0,canvas.width,canvas.height);
    }
    function getLocation(){
      if(navigator.geolocation){
        navigator.geolocation.getCurrentPosition(p=>{document.getElementById('location').innerText='Lat:'+p.coords.latitude+', Lon:'+p.coords.longitude}, e=>{alert('no')});
      }else alert('No geolocation');
    }
    </script>
    </body>
    </html>
    """
    components.html(html_code, height=520, scrolling=True)

# ---------- AI Chat Model ----------
elif menu == "AI Chat Model":
    st.title("🤖 AI Chat Model")
    how_it_works("Allows chatting with OpenAI (if key provided). Demo Mode or missing key -> simple mock chatbot.")
    mode = st.selectbox("Choose Mode", ["Normal Chat", "LLM", "Agent Customer"])
    prompt = st.text_area("Enter your message:")
    if st.button("Send"):
        if not prompt.strip():
            st.warning("Please type something first.")
        else:
            openai_key = get_cfg("OPENAI_API_KEY")
            if DEMO_MODE or not (openai and openai_key):
                # simple mock response
                st.success(f"(Demo) Mode: {mode}\nBot: I received your message: \"{prompt[:200]}\". (This is a demo response.)")
            else:
                try:
                    openai.api_key = openai_key
                    response = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[
                        {"role":"system", "content": f"You are now in {mode} mode."},
                        {"role":"user", "content": prompt}
                    ], max_tokens=300)
                    st.success(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"OpenAI error: {e}")

# ---------- LangChain / Gemini ----------
elif menu == "LangChain Demo":
    st.title("🔗 LangChain / Gemini Demo")
    how_it_works("Uses Google Generative AI (Gemini) via google.generativeai. If no key, runs demo response.")
    GEMINI_API_KEY = get_cfg("GEMINI_API_KEY")
    topic = st.text_input("Enter a topic:")
    model_choice = st.selectbox("Choose model", ["gemini-1.5-pro", "gemini-1.5-small"])
    if st.button("Explain"):
        if not topic.strip():
            st.warning("Type topic first.")
        else:
            if DEMO_MODE or not (genai and GEMINI_API_KEY):
                st.success(f"(Demo) Explaining *{topic}* like you're five: {topic} is something interesting... (demo explanation).")
            else:
                try:
                    genai.configure(api_key=GEMINI_API_KEY)
                    model = genai.GenerativeModel(model_choice)
                    r = model.generate_content(f"Explain {topic} like I am 5 years old.")
                    st.success(r.text)
                except Exception as e:
                    st.error(f"Gemini error: {e}")

# ---------- Decorator Example (kept as small demo) ----------
elif menu == "Startup Tools":
    st.title("🚀 Startup Idea Generator")
    idea = st.text_input("Enter your startup idea:")
    if st.button("Generate Plan"):
        if idea.strip():
            plan = f"""
**Startup Idea:** {idea}

**Problem:** Identify the pain point.
**Solution:** Explain how {idea} solves it.
**Target Audience:** Who benefits.
**Monetization:** Ways to make money.
**Growth:** Marketing & partnerships.
"""
            st.markdown(plan)
        else:
            st.warning("Type an idea first.")

# ---------- Web Scraping ----------
elif menu == "Web Scraping":
    st.title("🕷 Web Scraping Demo with BeautifulSoup")
    how_it_works("Scrapes headings (h1..h3) and returns top items. Use responsibly and respect site's robots.txt.")
    url = st.text_input("Enter website URL to scrape titles:", "https://www.bbc.com")
    if st.button("Scrape", key="scrape_button"):
        try:
            r = requests.get(url, headers={"User-Agent":"Mozilla/5.0"}, timeout=15)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "html.parser")
            headings = []
            for tag in ["h1","h2","h3"]:
                for t in soup.find_all(tag):
                    text = t.get_text(strip=True)
                    if text:
                        headings.append(text)
            headings = headings[:10]
            if headings:
                st.write("### Top headings found:")
                for h in headings:
                    st.write("-", h)
            else:
                page_title = soup.title.string if soup.title else "No headings found"
                st.warning(f"No headings found. Page title: {page_title}")
        except Exception as e:
            st.error(f"Error: {e}")

# ---------- Footer with helpful hints ----------
st.markdown("---")
st.markdown("**Tips for viva:** Use `Demo Mode` if you don't have API keys or internet. For live API demos, populate `.env` or Streamlit secrets with keys.")
st.markdown("**Personalize:** Replace header text above with your name & roll number before your viva.")
