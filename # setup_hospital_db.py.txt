# setup_hospital_db.py
# Run in terminal: python3 setup_hospital_db.py

from toydbms import ToyDB

# --- Initialize DB ---
db = ToyDB()

# --- Create Tables ---

# 1. Departments
print(db.create_table("departments", {
    "id": "INT",
    "name": "TEXT",
    "location": "TEXT"
}))

# 2. Medical Staff
print(db.create_table("medical_staff", {
    "id": "INT",
    "first_name": "TEXT",
    "last_name": "TEXT",
    "role": "TEXT",
    "department_id": "INT",
    "phone": "TEXT"
}))

# 3. Patients
print(db.create_table("patients", {
    "id": "INT",
    "first_name": "TEXT",
    "last_name": "TEXT",
    "dob": "TEXT",
    "gender": "TEXT",
    "phone": "TEXT",
    "address": "TEXT"
}))

# 4. Visits
print(db.create_table("visits", {
    "id": "INT",
    "patient_id": "INT",
    "staff_id": "INT",
    "visit_date": "TEXT",
    "reason": "TEXT",
    "department_id": "INT"
}))

# 5. Lab Tests
print(db.create_table("lab_tests", {
    "id": "INT",
    "visit_id": "INT",
    "test_name": "TEXT",
    "result": "TEXT",
    "test_date": "TEXT",
    "staff_id": "INT"
}))

# 6. Prescriptions
print(db.create_table("prescriptions", {
    "id": "INT",
    "visit_id": "INT",
    "medicine": "TEXT",
    "dosage": "TEXT",
    "duration": "TEXT",
    "staff_id": "INT"
}))

# 7. Diagnosis
print(db.create_table("diagnosis", {
    "id": "INT",
    "visit_id": "INT",
    "diagnosis": "TEXT",
    "notes": "TEXT",
    "staff_id": "INT"
}))

# 8. Payments
print(db.create_table("payments", {
    "id": "INT",
    "visit_id": "INT",
    "amount": "FLOAT",
    "payment_date": "TEXT",
    "method": "TEXT"
}))

print("\n✅ All tables created successfully!")

# --- Sample Inserts ---

# Departments
db.insert("departments", {"name": "Cardiology", "location": "1st Floor"})
db.insert("departments", {"name": "Neurology", "location": "2nd Floor"})

# Medical Staff
db.insert("medical_staff", {"first_name":"Alice","last_name":"Kariuki","role":"Doctor","department_id":1,"phone":"0712345678"})
db.insert("medical_staff", {"first_name":"John","last_name":"Otieno","role":"Nurse","department_id":2,"phone":"0723456789"})

# Patients
db.insert("patients", {"first_name":"Mary","last_name":"Wanjiku","dob":"1990-05-12","gender":"Female","phone":"0700111222","address":"Nairobi"})
db.insert("patients", {"first_name":"Peter","last_name":"Mwangi","dob":"1985-09-20","gender":"Male","phone":"0700222333","address":"Nairobi"})

# Visits
db.insert("visits", {"patient_id":1,"staff_id":1,"visit_date":"2025-11-23","reason":"Checkup","department_id":1})

# Lab Tests
db.insert("lab_tests", {"visit_id":1,"test_name":"Blood Test","result":"Normal","test_date":"2025-11-23","staff_id":2})

# Prescriptions
db.insert("prescriptions", {"visit_id":1,"medicine":"Paracetamol","dosage":"500mg","duration":"5 days","staff_id":1})

# Diagnosis
db.insert("diagnosis", {"visit_id":1,"diagnosis":"Healthy","notes":"Routine checkup","staff_id":1})

# Payments
db.insert("payments", {"visit_id":1,"amount":1000.0,"payment_date":"2025-11-23","method":"Cash"})

print("\n✅ Sample data inserted successfully!")

# --- Display Data ---
print("\n--- Departments ---")
print(db.select("departments"))

print("\n--- Medical Staff ---")
print(db.select("medical_staff"))

print("\n--- Patients ---")
print(db.select("patients"))

print("\n--- Visits ---")
print(db.select("visits"))
