import pandas as pd
import hashlib
import json

def hash_id(s):
    return hashlib.sha256(str(s).strip().lower().encode()).hexdigest()

# Load Excel
df = pd.read_excel("Spring 2026 - Final Exam Schedule.xlsx")

# Clean column names
df.columns = df.columns.str.strip()

data = {}

for _, row in df.iterrows():

    # Skip rows with empty student sets
    if pd.isna(row["Students Sets"]):
        continue

    # Split IDs by +
    student_ids = str(row["Students Sets"]).split("+")

    for sid in student_ids:

        sid = sid.strip()

        if not sid:
            continue

        h = hash_id(sid)

        exam = {
            "course": str(row["Subject"]),
            "date": str(row["Day"]),
            "time": str(row["Time"]),
            "room": str(row["Room"])
        }

        if h not in data:
            data[h] = []

        data[h].append(exam)

# Save JSON
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

print("Done ✅ data.json created")