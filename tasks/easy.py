from env.models import Patient, Vitals

easy_cases = [
    {
        "patient": Patient(
            age=55,
            gender="male",
            symptoms=["severe chest pain", "sweating", "shortness of breath"],
            vitals=Vitals(heart_rate=110, blood_pressure="160/95", temperature=37.1, oxygen_saturation=92),
            history=["hypertension", "smoker"]
        ),
        "ground_truth": "immediate"
    },
    {
        "patient": Patient(
            age=25,
            gender="female",
            symptoms=["mild sore throat", "runny nose", "cough"],
            vitals=Vitals(heart_rate=75, blood_pressure="120/80", temperature=37.5, oxygen_saturation=99),
            history=["none"]
        ),
        "ground_truth": "non-urgent"
    },
    {
        "patient": Patient(
            age=35,
            gender="male",
            symptoms=["moderate abdominal pain", "nausea", "vomiting for 2 hours"],
            vitals=Vitals(heart_rate=90, blood_pressure="130/85", temperature=38.0, oxygen_saturation=98),
            history=["none"]
        ),
        "ground_truth": "urgent"
    }
]
