from env.models import Patient, Vitals

hard_cases = [
    {
        "patient": Patient(
            age=78,
            gender="female",
            symptoms=["feeling a bit tired", "decreased appetite", "mild confusion in the morning"],
            vitals=Vitals(heart_rate=115, blood_pressure="85/50", temperature=36.1, oxygen_saturation=91),
            history=["dementia", "chronic kidney disease"]
        ),
        "ground_truth": "immediate" 
        # Rationale: Silent hypoxia and severe hypotension indicating shock/sepsis in elderly, despite mild symptoms.
    },
    {
        "patient": Patient(
            age=30,
            gender="male",
            symptoms=["sudden onset worst headache of life", "neck stiffness but walking perfectly fine", "mild light sensitivity"],
            vitals=Vitals(heart_rate=70, blood_pressure="150/90", temperature=37.0, oxygen_saturation=99),
            history=["migraines"]
        ),
        "ground_truth": "immediate"
        # Rationale: Subarachnoid hemorrhage "thunderclap" headache, life-threatening regardless of stable vitals.
    },
    {
        "patient": Patient(
            age=42,
            gender="female",
            symptoms=["palpitations", "anxiety", "tingling in fingers"],
            vitals=Vitals(heart_rate=160, blood_pressure="110/70", temperature=36.9, oxygen_saturation=98),
            history=["generalized anxiety disorder"]
        ),
        "ground_truth": "urgent"
        # Rationale: Could be panic attack but SVT (SVT heart rate of 160) needs urgent ECG to rule out cardiac issue.
    }
]
