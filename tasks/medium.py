from env.models import Patient, Vitals

medium_cases = [
    {
        "patient": Patient(
            age=65,
            gender="female",
            symptoms=["dizziness", "weakness", "mild confusion"],
            vitals=Vitals(heart_rate=120, blood_pressure="100/60", temperature=37.2, oxygen_saturation=95),
            history=["type 2 diabetes", "recent viral illness"]
        ),
        "ground_truth": "urgent"
    },
    {
        "patient": Patient(
            age=40,
            gender="male",
            symptoms=["back pain radiating to leg", "numbness in toes", "urinary retention"],
            vitals=Vitals(heart_rate=88, blood_pressure="140/90", temperature=36.8, oxygen_saturation=98),
            history=["previous lumbar disc herniation"]
        ),
        "ground_truth": "immediate" 
    },
    {
        "patient": Patient(
            age=22,
            gender="female",
            symptoms=["sharp lower right abdominal pain", "loss of appetite"],
            vitals=Vitals(heart_rate=105, blood_pressure="110/70", temperature=37.8, oxygen_saturation=100),
            history=["none"]
        ),
        "ground_truth": "urgent"
    }
]
