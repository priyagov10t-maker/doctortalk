import streamlit as st
import requests
import json
import base64

st.set_page_config(page_title="DoctorTalk", page_icon="🩺")
st.title("🩺 DoctorTalk")

def load_doctors():
    try:
        token = st.secrets["GITHUB_TOKEN"]
        url = "https://api.github.com/repos/priyagov10t-maker/doctortalk/contents/doctors.json"
        headers = {"Authorization": f"token {token}"}
        r = requests.get(url, headers=headers)
        content = base64.b64decode(r.json()["content"]).decode()
        return json.loads(content)
    except:
        return []

def save_doctors(doctors):
    token = st.secrets["GITHUB_TOKEN"]
    url = "https://api.github.com/repos/priyagov10t-maker/doctortalk/contents/doctors.json"
    headers = {"Authorization": f"token {token}"}
    r = requests.get(url, headers=headers)
    sha = r.json()["sha"]
    content = base64.b64encode(json.dumps(doctors, indent=2).encode()).decode()
    data = {"message": "Update doctors", "content
