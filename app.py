import streamlit as st
import json, os, time

st.set_page_config(page_title="DoctorTalk", page_icon="🩺")
st.title("🩺 DoctorTalk")

def load(f):
    if os.path.exists(f):
        with open(f) as x:
            try: return json.load(x)
            except: return []
    return []
def save(f, data):
    with open(f, "w") as x:
        json.dump(data, x, indent=2)

users = load("users.json")
doctors = load("doctors.json")
questions = load("questions.json")
chats = load("chat.json")
notifs = load("notifications.json")

# --- LOGIN / REGISTER ---
if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    st.subheader("Login / Register Karo")
    t1, t2 = st.tabs(["Login", "Register"])
    with t1:
        ln = st.text_input("Naam", key="ln")
        lp = st.text_input("Password", type="password", key="lp")
        role_l = st.selectbox("Tum kaun ho?", ["Patient", "Doctor"], key="rl")
        if st.button("Login Karo"):
            found = [u for u in users if u["name"]==ln and u["password"]==lp and u["role"]==role_l]
            if found:
                st.session_state.user = found[0]
                st.success("Login ho gaya!")
                st.rerun()
            else:
                st.error("Naam ya Password galat hai!")
    with t2:
        rn = st.text_input("Naya Naam", key="rn")
        rp = st.text_input("Naya Password", type="password", key="rp")
        role_r = st.selectbox("Tum kaun ho?", ["Patient", "Doctor"], key="rr")
        spec = st.text_input("Speciality (Doctor ho to)", key="rs")
        city = st.text_input("City", key="rc")
        if st.button("Register Karo"):
            if rn and rp:
                if any(u["name"]==rn for u in users):
                    st.error("Ye naam pehle se hai!")
                else:
                    users.append({"name": rn, "password": rp, "role": role_r})
                    save("users.json", users)
                    if role_r=="Doctor":
                        doctors.append({"name": rn, "speciality": spec, "city": city, "online": True})
                        save("doctors.json", doctors)
                    st.success("Register ho gaya! Ab Login karo!")
            else:
                st.error("Naam aur Password likho!")
    st.stop()

user = st.session_state.user
st.success(f"Namaste {user['name']} ({user['role']})!")
if st.button("Logout"):
    st.session_state.user = None
    st.rerun()

# --- NOTIFICATIONS ---
my_notifs = [n for n in notifs if n["to"]==user["name"]]
if my_notifs:
    st.warning(f"🔔 Tumhare liye {len(my_notifs)} Notification hai!")
    for n in my_notifs[-5:]:
        st.info(n["msg"])
    if st.button("Notifications Clear Karo"):
        notifs = [n for n in notifs if n["to"]!=user["name"]]
        save("notifications.json", notifs)
        st.rerun()

# Doctor Online toggle
if user["role"]=="Doctor":
    for i, d in enumerate(doctors):
        if d["name"]==user["name"]:
            is_on = d.get("online", False)
            st.write(f"Tum abhi: {'🟢 Online' if is_on else '🔴 Offline'}")
            if st.button("Online / Offline Badlo"):
                doctors[i]["online"] = not is_on
                save("doctors.json", doctors)
                # Sab patients ko notification
                for u in users:
                    if u["role"]=="Patient":
                        notifs.append({"to": u["name"], "msg": f"🟢 Doctor {user['name']} {'Online' if not is_on else 'Offline'} ho gaya!"})
                save("notifications.json", notifs)
                st.rerun()

tab1, tab2, tab3, tab4 = st.tabs(["👨‍⚕️ Doctors", "❓ Sawal Puchho", "💬 Sawal-Jawab + Dawai", "💬 Live Chat"])

with tab1:
    for d in doctors:
        dot = "🟢 Online Hai" if d.get("online") else "🔴 Offline Hai"
        st.write(f"**{d['name']}** - {d.get('speciality','')} | {d.get('city','')} | {dot}")

with tab2:
    if user["role"]=="Patient":
        dnames = [d["name"] for d in doctors]
        if dnames:
            sel = st.selectbox("Kis Doctor se puchhna hai?", dnames)
            sel_doc = [d for d in doctors if d["name"]==sel][0]
            if sel_doc.get("online"):
                st.success(f"{sel} Online Hai! Jaldi jawab milega!")
            else:
                st.warning(f"{sel} Offline Hai")
            q = st.text_area("Tumhara Sawal")
            if st.button("Sawal Bhejo"):
                if q:
                    questions.append({"patient": user["name"], "doctor": sel, "question": q, "answer": "", "medicine": ""})
                    save("questions.json", questions)
                    notifs.append({"to": sel, "msg": f"❓ {user['name']} ne naya Sawal bheja: {q}"})
                    save("notifications.json", notifs)
                    st.success("Sawal bhej diya!")
                    st.rerun()
    else:
        st.info("Doctor ko Sawal nahi puchhna hai, Jawab dena hai!")

with tab3:
    for i, qq in enumerate(questions):
        if user["role"]=="Patient" and qq["patient"]!=user["name"]:
            continue
        if user["role"]=="Doctor" and qq["doctor"]!=user["name"]:
            continue
        st.markdown(f"**{qq['patient']} -> {qq['doctor']}**")
        st.write(f"Sawal: {qq['question']}")
        if qq.get("answer"):
            st.success(f"Jawab: {qq['answer']}")
            if qq.get("medicine"):
                st.info(f"💊 Dawai: {qq['medicine']}")
        elif user["role"]=="Doctor":
            ans = st.text_input(f"Jawab - {qq['patient']} ke liye", key=f"a{i}")
            med = st.text_input(f"Dawai likho", key=f"m{i}")
            if st.button("Jawab + Dawai Bhejo", key=f"b{i}"):
                if ans:
                    questions[i]["answer"] = ans
                    questions[i]["medicine"] = med
                    save("questions.json", questions)
                    notifs.append({"to": qq["patient"], "msg": f"💬 Doctor {user['name']} ne Jawab diya! Dawai: {med}"})
                    save("notifications.json", notifs)
                    st.success("Bhej diya!")
                    st.rerun()
        st.divider()

with tab4:
    st.subheader("Live Chat")
    # Chat partner
    if user["role"]=="Patient":
        partners = [d["name"] for d in doctors]
    else:
        partners = list(set([q["patient"] for q in questions if q["doctor"]==user["name"]]))
        if not partners:
            partners = [u["name"] for u in users if u["role"]=="Patient"]
    if partners:
        partner = st.selectbox("Kisse Chat karni hai?", partners)
        # Show chat
        my_chat = [c for c in chats if (c["from"]==user["name"] and c["to"]==partner) or (c["from"]==partner and c["to"]==user["name"])]
        for c in my_chat[-20:]:
            if c["from"]==user["name"]:
                st.markdown(f"**Tum:** {c['msg']}")
            else:
                st.markdown(f"**{c['from']}:** {c['msg']}")
        msg = st.text_input("Message likho...", key="chatmsg")
        if st.button("Bhejo ➤"):
            if msg:
                chats.append({"from": user["name"], "to": partner, "msg": msg})
                save("chat.json", chats)
                notifs.append({"to": partner, "msg": f"💬 {user['name']} ne Chat me message bheja: {msg}"})
                save("notifications.json", notifs)
                st.rerun()
        if st.button("Chat Refresh Karo 🔄"):
            st.rerun()
