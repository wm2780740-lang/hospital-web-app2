import streamlit as st
import heapq
import pandas as pd


st.set_page_config(page_title="Hospital Dashboard", layout="wide", page_icon="🏥")


patients = [
    {"id": "P14", "name": "Mona Ahmed", "urgency": 3, "arrival": 45, "resource": "Room"},
    {"id": "P1", "name": "Omar Ali", "urgency": 5, "arrival": 10, "resource": "Doctor"},
    {"id": "P22", "name": "Sara Hassan", "urgency": 4, "arrival": 15, "resource": "Doctor"},
    {"id": "P5", "name": "John Doe", "urgency": 5, "arrival": 5, "resource": "Room"},
    {"id": "P18", "name": "Laila Mahmoud", "urgency": 1, "arrival": 120, "resource": "Equipment"},
    {"id": "P9", "name": "Yassin Idris", "urgency": 5, "arrival": 60, "resource": "Equipment"},
    {"id": "P3", "name": "Amna Osman", "urgency": 4, "arrival": 2, "resource": "Equipment"},
    {"id": "P26", "name": "Khalid Saeed", "urgency": 1, "arrival": 30, "resource": "Room"},
    {"id": "P7", "name": "Huda Faisal", "urgency": 4, "arrival": 55, "resource": "Doctor"},
    {"id": "P12", "name": "Adam Bakri", "urgency": 1, "arrival": 8, "resource": "Equipment"},
    {"id": "P20", "name": "Noor Eldin", "urgency": 2, "arrival": 90, "resource": "Room"},
    {"id": "P2", "name": "Fatimah Issa", "urgency": 3, "arrival": 12, "resource": "Room"},
    {"id": "P17", "name": "Zainab Adil", "urgency": 5, "arrival": 25, "resource": "Room"},
    {"id": "P11", "name": "Mustafa Nur", "urgency": 4, "arrival": 40, "resource": "Room"},
    {"id": "P25", "name": "Rayan Khalid", "urgency": 5, "arrival": 33, "resource": "Doctor"},
    {"id": "P6", "name": "Samir Jumaa", "urgency": 1, "arrival": 14, "resource": "Equipment"},
    {"id": "P19", "name": "Eman Yousif", "urgency": 3, "arrival": 70, "resource": "Doctor"},
    {"id": "P4", "name": "Hamza Tariq", "urgency": 2, "arrival": 85, "resource": "Doctor"},
    {"id": "P13", "name": "Salma Bashir", "urgency": 5, "arrival": 22, "resource": "Doctor"},
    {"id": "P28", "name": "Ibrahim Hamid", "urgency": 3, "arrival": 18, "resource": "Doctor"},
    {"id": "P8", "name": "Mariam Saleh", "urgency": 3, "arrival": 37, "resource": "Room"},
    {"id": "P15", "name": "Ahmed Kamal", "urgency": 2, "arrival": 11, "resource": "Equipment"},
    {"id": "P21", "name": "Nadia Tahir", "urgency": 5, "arrival": 50, "resource": "Equipment"},
    {"id": "P10", "name": "Usman Gafar", "urgency": 2, "arrival": 4, "resource": "Doctor"},
    {"id": "P24", "name": "Hind Abbas", "urgency": 2, "arrival": 28, "resource": "Equipment"},
    {"id": "P27", "name": "Badr Eldin", "urgency": 4, "arrival": 100, "resource": "Equipment"},
    {"id": "P16", "name": "Rawia Hamed", "urgency": 4, "arrival": 75, "resource": "Doctor"},
    {"id": "P23", "name": "Yousif Musa", "urgency": 3, "arrival": 150, "resource": "Room"},
    {"id": "P29", "name": "Aisha Omar", "urgency": 2, "arrival": 31, "resource": "Room"},
    {"id": "P30", "name": "Gamal Hassan", "urgency": 5, "arrival": 300, "resource": "Equipment"}
]


pq = []
for p in patients:
    # Max-heap using negative urgency
    heapq.heappush(pq, (-p["urgency"], p["arrival"], p))

waiting_queue = []
while pq:
    _, _, p = heapq.heappop(pq)
    waiting_queue.append(p)

doctor_queue = [p for p in waiting_queue if p["resource"] == "Doctor"]
room_queue = [p for p in waiting_queue if p["resource"] == "Room"]
equipment_queue = [p for p in waiting_queue if p["resource"] == "Equipment"]

# Resource Capacity
resources = {"Doctor": [0] * 5, "Room": [0] * 4, "Equipment": [0] * 3}
schedule = []

t = 0
while doctor_queue or room_queue or equipment_queue:
    # Doctor Allocation
    for i in range(5):
        if resources["Doctor"][i] <= t and doctor_queue and doctor_queue[0]["arrival"] <= t:
            p = doctor_queue.pop(0)
            schedule.append({"ID": p["id"], "Resource": "Doctor", "Start": t, "End": t + 10, "Urgency": p["urgency"]})
            resources["Doctor"][i] = t + 10


    for i in range(4):
        if resources["Room"][i] <= t and room_queue and room_queue[0]["arrival"] <= t:
            p = room_queue.pop(0)
            schedule.append({"ID": p["id"], "Resource": "Room", "Start": t, "End": t + 10, "Urgency": p["urgency"]})
            resources["Room"][i] = t + 10


    for i in range(3):
        if resources["Equipment"][i] <= t and equipment_queue and equipment_queue[0]["arrival"] <= t:
            p = equipment_queue.pop(0)
            schedule.append(
                {"ID": p["id"], "Resource": "Equipment", "Start": t, "End": t + 10, "Urgency": p["urgency"]})
            resources["Equipment"][i] = t + 10
    t += 10
    if t > 1000: break


st.title("🏥 Hospital Resource Dashboard")
st.markdown("Welcome! This dashboard displays resource allocation based on patient priority and arrival time.")


st.write("---")
c1, c2, c3 = st.columns(3)
c1.metric("🩺 Doctors Available", "5 Units")
c2.metric("🛏 Rooms Available", "4 Units")
c3.metric("⚙ Equipment Units", "3 Units")


st.write("---")
tab1, tab2 = st.tabs(["📋 Waiting Queue (Priority Order)", "📅 Final Assignment Schedule"])

with tab1:
    st.subheader("Patients Ranked by Urgency & Arrival")
    df_waiting = pd.DataFrame(waiting_queue)
    st.dataframe(df_waiting, use_container_width=True)

with tab2:
    st.subheader("Resource Allocation & Time Slots")
    df_schedule = pd.DataFrame(schedule)
    st.table(df_schedule)


st.write("---")
col_a, col_b, col_c = st.columns(3)
delayed = len([s for s in schedule if s["Start"] > 120])

col_a.success(f"Total Patients: {len(patients)}")
col_b.info(f"Successfully Scheduled: {len(schedule)}")
col_c.error(f"Delayed Patients (>120min): {delayed}")