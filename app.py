import streamlit as st
import requests
import json
import base64

st.set_page_config(page_title="DoctorTalk", page_icon="🩺")
st.title("🩺 DoctorTalk")

REPO = "priyagov10t-maker/doctortalk"

def load_file(filename):
    try:
        token = st.secrets["GITHUB_TOKEN"]
        url = f"https://api.github.com/repos/{REPO}/contents/{filename}"
        headers = {"Authorization": f"token {token}"}
        r = requests.get(url, headers=headers)
        content = base64.b64decode(r.json()["content"]).decode()
        return json.loads(content)
    except:
        return []

def save_file(filename, data):
    token = st.secrets["GITHUB_TOKEN"]
    url = f"https://api.github.com/repos/{REPO}/contents/{filename}"
    headers = {"Authorization": f"token {token}"}
    r = requests.get(url, headers=headers)
    sha = r.json().get("sha")
    content = base64.b64encode(json.dumps(data, indent=2).encode()).decode()
    body = {"message": f"Update {filename}", "content": content}
    if sha:
        body["sha"] = sha
    requests.put(url, headers=headers, json=body)

doctors = load_file("doctors.json")
patients = load_file("patients.json")

tab1, tab2, tab3 = st.tabs(["👀 Doctors Dekho", "➕ Doctor Add Karo", "🧑 Patient Puchho"])

with tab1:
    if not doctors:
        st.info("Abhi koi doctor nahi hai. Pehle Doctor Add karo!")
    for d in doctors:
        st.success(f"**{d['name']}** - {d['speciality']} | {d['city']} | 📞 {d['phone']}")
    st.divider()
    st.subheader("📩 Patients ke Sawal")
    if not patients:
        st.info("Abhi koi sawal nahi aaya.")
    for p in patients:
        st.warning(f"**{p['pname']}** ne {p['doctor']} se puchha:\n\n{p['question']}")

with tab2:
    name = st.text_input("Doctor ka Naam")
    speciality = st.text_input("Speciality (Jaise: Heart, Skin)")
    city = st.text_input("City")
    phone = st.text_input("Phone Number")
    if st.button("Doctor Save Karo"):
        if name and phone:
            doctors.append({"name": name, "speciality": speciality, "city": city, "phone": phone})
            save_file("doctors.json", doctors)
            st.success("Doctor Save ho gaya! ✅")
            st.rerun()
        else:
            st.error("Naam aur Phone zaroori hai!")

with tab3:
    pname = st.text_input("Tumhara Naam")
    question = st.text_area("Apni Problem / Sawal Likho")
    if doctors:
        dnames = [d['name'] + " - " + d['speciality'] for d in doctors]
        selected = st.selectbox("Kis Doctor se Puchhna hai?", dnames)
    else:
        selected = ""
        st.warning("Pehle Doctor Add karo!")
    if st.button("Sawal Bhejo"):
        if pname and question and selected:
            patients.append({"pname": pname, "doctor": selected, "question": question})
            save_file("patients.json", patients)
            st.success(f"Ho gaya! {pname}, tumhara sawal {selected} ko bhej diya! ✅")
            st.rerun()
        else:
            st.error("Naam, Sawal aur Doctor sab chahiye!")
