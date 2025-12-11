import requests

# 1. PEGA TU TOKEN AQUÍ (El chorizo largo eyJ...)
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhZG1pbkBwZW5ndWluLmNvbSIsInJvbGUiOiJyZWNlcHRpb25pc3QiLCJleHAiOjE3NjQ4NzYwNjl9.d2QrHtH01HQLANKxsPyYzWtcC8elL65ZSMNnhFptEg8"
# URL de tu servicio de pacientes
URL = "http://localhost:8001/patients"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

pacientes = [
    {"first_name": "Lionel", "last_name": "Messi", "dni": "DNI-101010", "birth_date": "1987-06-24", "email": "lio@campeon.com"},
    {"first_name": "Harry", "last_name": "Potter", "dni": "WIZ-001", "birth_date": "1980-07-31", "email": "h.potter@hogwarts.edu"},
    {"first_name": "Taylor", "last_name": "Swift", "dni": "TS-1989", "birth_date": "1989-12-13", "email": "taylor@music.com"},
    {"first_name": "Mario", "last_name": "Bros", "dni": "NTDO-64", "birth_date": "1985-09-13", "email": "mario@mushroom.kingdom"},
    {"first_name": "Son", "last_name": "Goku", "dni": "DBZ-9000", "birth_date": "1984-04-16", "email": "goku@capsulecorp.com"},
    {"first_name": "Tony", "last_name": "Stark", "dni": "AVGR-001", "birth_date": "1970-05-29", "email": "tony@starkindustries.com"},
    {"first_name": "Marie", "last_name": "Curie", "dni": "RAD-002", "birth_date": "1867-11-07", "email": "marie@science.org"},
    {"first_name": "Jack", "last_name": "Sparrow", "dni": "PIR-333", "birth_date": "1990-01-01", "email": "captain@blackpearl.sea"},
    {"first_name": "Barbie", "last_name": "Roberts", "dni": "MAT-1959", "birth_date": "1959-03-09", "email": "barbie@dreamhouse.com"},
    {"first_name": "Darth", "last_name": "Vader", "dni": "SITH-66", "birth_date": "1977-05-25", "email": "lord@empire.gov"}
]

print("🐧 Iniciando carga masiva de pacientes...")

for p in pacientes:
    try:
        response = requests.post(URL, json=p, headers=headers)
        if response.status_code == 200:
            print(f"✅ Paciente creado: {p['first_name']} {p['last_name']}")
        else:
            print(f"❌ Error con {p['first_name']}: {response.text}")
    except Exception as e:
        print(f"🔥 Error de conexión: {e}")

print("🏁 Carga finalizada.")