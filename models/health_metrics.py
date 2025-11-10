from enum import Enum
from typing import Dict, Tuple

class HealthStatus(Enum):
    EXCELLENT = "Excelente"
    GOOD = "Bom"
    MODERATE = "Moderado"
    POOR = "Ruim"
    CRITICAL = "Crítico"
    
    def __lt__(self, other):
        order = [HealthStatus.EXCELLENT, HealthStatus.GOOD, HealthStatus.MODERATE, HealthStatus.POOR, HealthStatus.CRITICAL]
        return order.index(self) < order.index(other)
    
    def __gt__(self, other):
        order = [HealthStatus.EXCELLENT, HealthStatus.GOOD, HealthStatus.MODERATE, HealthStatus.POOR, HealthStatus.CRITICAL]
        return order.index(self) > order.index(other)

class HealthMetrics:    
    # Parâmetros de IMC (OMS)
    BMI_RANGES = {
        (0, 18.5): (HealthStatus.POOR, "Abaixo do peso"),
        (18.5, 25): (HealthStatus.EXCELLENT, "Peso normal"),
        (25, 30): (HealthStatus.MODERATE, "Sobrepeso"),
        (30, 35): (HealthStatus.POOR, "Obesidade Grau I"),
        (35, 40): (HealthStatus.POOR, "Obesidade Grau II"),
        (40, float('inf')): (HealthStatus.CRITICAL, "Obesidade Grau III")
    }
    
    # Parâmetros de Gordura Corporal CORRIGIDOS
    BODY_FAT_RANGES = {
        'male': {
            (0, 2): (HealthStatus.CRITICAL, "Perigosamente baixa"),
            (2, 6): (HealthStatus.POOR, "Muito baixa"),
            (6, 14): (HealthStatus.EXCELLENT, "Atleta"),
            (14, 18): (HealthStatus.GOOD, "Boa forma"),
            (18, 25): (HealthStatus.MODERATE, "Aceitável"),
            (25, float('inf')): (HealthStatus.POOR, "Obeso")
        },
        'female': {
            (0, 10): (HealthStatus.CRITICAL, "Perigosamente baixa"),
            (10, 14): (HealthStatus.POOR, "Muito baixa"),
            (14, 21): (HealthStatus.EXCELLENT, "Atleta"),
            (21, 25): (HealthStatus.GOOD, "Boa forma"),
            (25, 32): (HealthStatus.MODERATE, "Aceitável"),
            (32, float('inf')): (HealthStatus.POOR, "Obeso")
        }
    }
    
    # Parâmetros de Pressão Arterial CORRIGIDOS
    BLOOD_PRESSURE_RANGES = {
        'systolic': {
            (0, 90): (HealthStatus.POOR, "Hipotensão"),
            (90, 120): (HealthStatus.EXCELLENT, "Normal"),
            (120, 130): (HealthStatus.GOOD, "Elevada"),
            (130, 140): (HealthStatus.MODERATE, "Hipertensão Estágio 1"),
            (140, 180): (HealthStatus.POOR, "Hipertensão Estágio 2"),
            (180, float('inf')): (HealthStatus.CRITICAL, "Crise Hipertensiva")
        },
        'diastolic': {
            (0, 60): (HealthStatus.POOR, "Hipotensão"),
            (60, 80): (HealthStatus.EXCELLENT, "Normal"),
            (80, 90): (HealthStatus.MODERATE, "Hipertensão Estágio 1"),
            (90, 120): (HealthStatus.POOR, "Hipertensão Estágio 2"),
            (120, float('inf')): (HealthStatus.CRITICAL, "Crise Hipertensiva")
        }
    }
    
    # Parâmetros de Glicose
    GLUCOSE_RANGES = {
        (0, 70): (HealthStatus.POOR, "Hipoglicemia"),
        (70, 100): (HealthStatus.EXCELLENT, "Normal"),
        (100, 126): (HealthStatus.MODERATE, "Pré-diabetes"),
        (126, 200): (HealthStatus.POOR, "Diabetes"),
        (200, float('inf')): (HealthStatus.CRITICAL, "Hiperglicemia Grave")
    }
    
    @classmethod
    def calculate_bmi_status(cls, weight: float, height: float) -> Tuple[HealthStatus, str, float]:
        # Calcula IMC e retorna status
        bmi = weight / (height ** 2)
        for (min_val, max_val), (status, description) in cls.BMI_RANGES.items():
            if min_val <= bmi < max_val:
                return status, description, bmi
        return HealthStatus.MODERATE, "Não classificado", bmi
    
    @classmethod
    def calculate_body_fat_status(cls, body_fat: float, gender: str = 'male') -> Tuple[HealthStatus, str]:
        # Analisa gordura corporal
        ranges = cls.BODY_FAT_RANGES.get(gender, cls.BODY_FAT_RANGES['male'])
        for (min_val, max_val), (status, description) in ranges.items():
            if min_val <= body_fat < max_val:
                return status, description
        return HealthStatus.MODERATE, "Não classificado"
    
    @classmethod
    def calculate_blood_pressure_status(cls, systolic: int, diastolic: int) -> Tuple[HealthStatus, str]:
        # Analisa pressão arterial
        sys_status, sys_desc = cls._get_range_status(systolic, cls.BLOOD_PRESSURE_RANGES['systolic'])
        dia_status, dia_desc = cls._get_range_status(diastolic, cls.BLOOD_PRESSURE_RANGES['diastolic'])
        
        # Considera o pior status entre sistólica e diastólica
        status = max([sys_status, dia_status], key=lambda s: list(HealthStatus).index(s))
        
        # Descrição combinada
        if sys_status == dia_status:
            description = sys_desc
        else:
            # Se ambos são bons mas diferentes, usa "Normal"
            if (sys_status in [HealthStatus.EXCELLENT, HealthStatus.GOOD] and 
                dia_status in [HealthStatus.EXCELLENT, HealthStatus.GOOD]):
                description = "Normal"
            else:
                description = f"Sistólica: {sys_desc}, Diastólica: {dia_desc}"
        
        return status, description
    
    @classmethod
    def calculate_glucose_status(cls, glucose: float) -> Tuple[HealthStatus, str]:
        # Analisa nível de glicose
        return cls._get_range_status(glucose, cls.GLUCOSE_RANGES)
    
    @classmethod
    def _get_range_status(cls, value: float, ranges: Dict) -> Tuple[HealthStatus, str]:
        # Método auxiliar para encontrar status em ranges
        for (min_val, max_val), (status, description) in ranges.items():
            if min_val <= value < max_val:
                return status, description
        return HealthStatus.MODERATE, "Não classificado"