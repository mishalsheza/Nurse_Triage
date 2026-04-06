from pydantic import BaseModel, ConfigDict
from typing import List, Literal

class Vitals(BaseModel):
    heart_rate: int
    blood_pressure: str
    temperature: float
    oxygen_saturation: int

class Patient(BaseModel):
    age: int
    gender: Literal["male", "female"]
    symptoms: List[str]
    vitals: Vitals
    history: List[str]

    model_config = ConfigDict(extra="forbid")
