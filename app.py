
import streamlit as st
import time

st.set_page_config(page_title="DoctorTalk", page_icon="🩺")
st.image("doctortalk.jpg", width=150)
st.title("DoctorTalk 🩺")

# Data save karne ke liye
if "doctors" not in st.session_state:
    st.session_state.doctors = []
if "patients" not in st.session_state:
    st.session_state.patients = []
if "chats" not in st.session_state:
    st.session_state.chats = {}
if "user_type" not in st.session_state:
    st.session_state.user_type = None
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# 1. PEHLE CHUNO - TUM KAUN HO?
if st.session_state.user_type is None:
    st.header("Tum Kaun Ho?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👩‍⚕️ Main Patient Hu"):
            st.session_state.user_type = "patient"
            st.rerun()
    with col2:
        if st.button("🩺 Main Doctor Hu"):
            st.session_state.user_type = "doctor"
            st.rerun()
    st.stop()

# 2. REGISTER FORM
if st.session_state.user_name == "":
    st.header(f"{st.session_state.user_type} Register Karo")
    name = st.text_input("Apna Naam Likho")
    phone = st.text_input("WhatsApp Number")
    if st.session_state.user_type == "doctor":
        spl = st.selectbox("Kis Cheez Ke Doctor Ho?", ["General", "Baccho Ke", "Skin", "Mahila Rog"])
        fees = st.text_input("Fees Kitni Hai? (Jaise 200)")
        if st.button("Register Karo - Doctor"):
            if name and phone:
                st.session_state.doctors.append({"name": name, "phone": phone, "spl": spl, "fees": fees, "online": False})
                st.session_state.user_name = name
                st.success("Doctor Register Ho Gaya!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Naam aur Number bharo")
    else:
        if st.button("Register Karo - Patient"):
            if name and phone:
                st.session_state.patients.append({"name": name, "phone": phone})
                st.session_state.user_name = name
                st.success("Patient Register Ho Gaya!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Naam aur Number bharo")
    st.stop()

st.write(f"Namaste, **{st.session_state.user_name}** 👋")

# 3. DOCTOR KA ONLINE / OFFLINE BUTTON
if st.session_state.user_type == "doctor":
    st.subheader("Tumhara Status")
    for d in st.session_state.doctors:
        if d["name"] == st.session_state.user_name:
            if st.button("🟢 Online Ho Jao" if not d["online"] else "⚫ Offline Ho Jao"):
                d["online"] = not d["online"]
                st.rerun()
            st.write("Status:", "🟢 Online Ho" if d["online"] else "⚫ Offline Ho")

# 4. NOTIFICATION - KAUN DOCTOR ONLINE HAI
st.subheader("🔔 Notification")
online_docs = [d for d in st.session_state.doctors if d["online"]]
if online_docs:
    for d in online_docs:
        st.success(f"🟢 {d['name']} Online Hai - Abhi Baat Karo!")
else:
    st.info("Abhi koi Doctor Online nahi hai. Tum sawal bhej do, Doctor aake jawab dega.")

# 5. DOCTOR LIST + CHAT
st.subheader("Doctor List")
if not st.session_state.doctors:
    st.write("Abhi koi Doctor Register nahi hua hai.")
else:
    for d in st.session_state.doctors:
        status = "🟢 Online Hai" if d["online"] else "⚫ Offline Hai"
        with st.expander(f"{d['name']} - {d['spl']} - {status} - Fees {d['fees']} Rs"):
            st.write(f"WhatsApp: {d['phone']}")
            # Chat
            key = f"{st.session_state.user_name}_{d['name']}"
            if key not in st.session_state.chats:
                st.session_state.chats[key] = []
            for msg in st.session_state.chats[key]:
                st.write(msg)
            msg = st.text_input(f"{d['name']} ko sawal bhejo", key=key+"_input")
            if st.button("Bhejo", key=key+"_btn"):
                if msg:
                    st.session_state.chats[key].append(f"👤 {st.session_state.user_name}: {msg}")
                    if not d["online"]:
                        st.session_state.chats[key].append("ℹ️ Doctor Offline hai, tumhara sawal save ho gaya. Doctor aake jawab dega.")
                    st.rerun()
            # Doctor jawab de sakta hai
            if st.session_state.user_type == "doctor" and d["name"] == st.session_state.user_name:
                reply = st.text_input("Patient ko jawab do", key=key+"_reply")
                if st.button("Jawab Bhejo", key=key+"_reply_btn"):
                    if reply:
                        st.session_state.chats[key].append(f"🩺 Dr. {d['name']}: {reply}")
                        st.rerun()

if st.button("Logout / Wapas Jao"):
    st.session_state.user_type = None
    st.session_state.user_name = ""
    st.rerun()
