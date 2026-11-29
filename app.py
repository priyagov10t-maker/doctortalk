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
    data = {"message": "Update doctors", "content": content, "sha": sha}
    requests.put(url, headers=headers, json=data)

doctors = load_doctors()

tab1, tab2 = st.tabs(["👀 Doctors Dekho", "➕ Doctor Add Karo"])

with tab1:
    if not doctors:
        st.info("Abhi koi doctor nahi hai. Add karo!")
    for d in doctors:
        st.success(f"**{d['name']}** - {d['speciality']} | {d['city']} | 📞 {d['phone']}")

with tab2:
    name = st.text_input("Doctor ka Naam")
    speciality = st.text_input("Speciality (Jaise: Heart, Skin)")
    city = st.text_input("City")
    phone = st.text_input("Phone Number")
    if st.button("Save Karo"):
        if name and phone:
            doctors.append({"name": name, "speciality": speciality, "city": city, "phone": phone})
            save_doctors(doctors)
            st.success("Ho gaya Save! ✅")
            st.rerun()
        else:
            st.error("Naam aur Phone zaroori hai!")
