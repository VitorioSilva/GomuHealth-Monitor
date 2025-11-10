from dataclasses import dataclass
from datetime import datetime

@dataclass
class Patient:
    name: str  # nome
    age: int  # idade
    weight: float  # kg
    body_fat: float  # porcentagem
    systolic_pressure: int  # mmHg
    diastolic_pressure: int  # mmHg
    glucose_level: float  # mg/dL
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()