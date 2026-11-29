import streamlit as st

st.set_page_config(page_title="DoctorTalk", page_icon="🩺")

# --- LOGO ---
try:
    st.image("doctortalk.jpg", width=150)
except:
    st.write("🩺")

st.title("DoctorTalk")
st.write("Doctor chuno, WhatsApp ya Call karo!")

if "doctors" not in st.session_state:
    st.session_state.doctors = [
        {"name": "Ramesh Sharma", "special": "General Doctor", "phone": "9876543210"},
        {"name": "Priya Verma", "special": "Bachho Ke Doctor", "phone": "9876543211"},
    ]
if "questions" not in st.session_state:
    st.session_state.questions = []

# --- ONLINE DOCTORS ---
st.header("🟢 Online Doctors")

for d in st.session_state.doctors:
    st.subheader(f"👨‍⚕️ Dr. {d['name']} - {d['special']}")
    wa_link = f"https://wa.me/91{d['phone']}?text=Namaste Doctor, mujhe DoctorTalk se baat karni hai"
    call_link = f"tel:+91{d['phone']}"
    
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("💬 WhatsApp Karo", wa_link)
    with col2:
        st.link_button("📞 Call Karo", call_link)
    st.divider()

# --- PATIENT SAWAL ---
st.header("Apna Sawal Puchho")
name = st.text_input("Apna Naam Likho")
question = st.text_area("Apna Sawal Likho")

if st.button("Sawal Bhejo"):
    if name and question:
        st.session_state.questions.append({"name": name, "question": question})
        st.success(f"Dhanyavaad {name}! Doctor jaldi jawab dega.")
    else:
        st.warning("Naam aur Sawal dono likho!")

# --- DOCTOR REGISTER ---
st.sidebar.title("Doctor Ke Liye")
d_name = st.sidebar.text_input("Doctor ka Naam")
d_special = st.sidebar.selectbox("Kis Cheez Ke Doctor Ho?", ["General Doctor", "Bachho Ke Doctor", "Skin Doctor", "Pet Dard Doctor", "Dant Doctor"])
d_phone = st.sidebar.text_input("Apna WhatsApp / Call Number - 10 ank ka")

if st.sidebar.button("Online Ho Jao"):
    if d_name and len(d_phone) == 10:
        st.session_state.doctors.append({"name": d_name, "special": d_special, "phone": d_phone})
        st.sidebar.success(f"Dr. {d_name} Online ho gaye!")
        st.rerun()
    else:
        st.sidebar.warning("Naam aur 10 ank ka Number sahi se likho!")
