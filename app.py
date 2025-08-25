import streamlit as st
import sqlite3

DB = "data.db"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        date TEXT,
        location TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS registrations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_id INTEGER,
        name TEXT,
        email TEXT,
        FOREIGN KEY(event_id) REFERENCES events(id)
    )""")
    conn.commit()
    conn.close()

def add_event(title, date, location):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT INTO events(title,date,location) VALUES(?,?,?)",(title,date,location))
    conn.commit(); conn.close()

def get_events():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT * FROM events")
    rows = cur.fetchall()
    conn.close()
    return rows

def register_user(event_id, name, email):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT INTO registrations(event_id,name,email) VALUES(?,?,?)",(event_id,name,email))
    conn.commit(); conn.close()

def get_registrations():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""SELECT r.id, r.name, r.email, e.title 
                   FROM registrations r JOIN events e ON r.event_id=e.id""")
    rows = cur.fetchall()
    conn.close()
    return rows

# --- Streamlit UI ---
init_db()
st.title("🎫 Event Registration System")

menu = st.sidebar.radio("Navigation", ["Add Event", "Register", "View Events", "View Registrations"])

if menu == "Add Event":
    st.subheader("Create a New Event")
    title = st.text_input("Event Title")
    date = st.date_input("Event Date")
    location = st.text_input("Location")
    if st.button("Save Event"):
        add_event(title, str(date), location)
        st.success("✅ Event added successfully!")

elif menu == "Register":
    st.subheader("Register for an Event")
    events = get_events()
    if events:
        event_options = {f"{e[1]} ({e[2]})": e[0] for e in events}
        choice = st.selectbox("Choose Event", list(event_options.keys()))
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        if st.button("Register"):
            register_user(event_options[choice], name, email)
            st.success("🎉 Registered successfully!")
    else:
        st.warning("No events available. Please add an event first.")

elif menu == "View Events":
    st.subheader("📅 All Events")
    events = get_events()
    if events:
        for e in events:
            st.write(f"**{e[1]}** — {e[2]} at {e[3]}")
    else:
        st.info("No events found.")

elif menu == "View Registrations":
    st.subheader("👥 Registrations")
    regs = get_registrations()
    if regs:
        for r in regs:
            st.write(f"{r[1]} ({r[2]}) → Event: {r[3]}")
    else:
        st.info("No registrations yet.")