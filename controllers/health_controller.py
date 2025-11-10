from models.patient import Patient
from models.health_metrics import HealthMetrics, HealthStatus
from utils.validators import InputValidator

class HealthController:
    def __init__(self):
        self.patients = []
    
    def analyze_patient(self, patient_data: dict) -> dict:
        # Analisa os dados do paciente e retorna resultados completos
        try:
            # Valida dados
            if not InputValidator.validate_patient_data(patient_data):
                return {"error": "Dados inválidos"}
            
            # Remove campos extras que não estão na classe Patient
            patient_data_for_model = patient_data.copy()
            gender = patient_data_for_model.pop('gender', 'male')
            height = patient_data_for_model.pop('height', 1.70)
            
            # Cria objeto paciente
            patient = Patient(**patient_data_for_model)
            
            # Realiza análises
            bmi_status, bmi_desc, bmi_value = HealthMetrics.calculate_bmi_status(
                patient.weight, height
            )
            
            body_fat_status, body_fat_desc = HealthMetrics.calculate_body_fat_status(
                patient.body_fat, gender
            )
            
            bp_status, bp_desc = HealthMetrics.calculate_blood_pressure_status(
                patient.systolic_pressure, patient.diastolic_pressure
            )
            
            glucose_status, glucose_desc = HealthMetrics.calculate_glucose_status(
                patient.glucose_level
            )
            
            # Análise geral - usa a lógica correta de comparação
            all_statuses = [bmi_status, body_fat_status, bp_status, glucose_status]
            overall_status = max(all_statuses, key=lambda s: list(HealthStatus).index(s))
            
            # Gera orientações
            recommendations = self._generate_recommendations(
                bmi_status, body_fat_status, bp_status, glucose_status
            )
            
            # Gera mensagem de voz
            voice_message = self._generate_voice_message(
                patient.name, overall_status, recommendations
            )
            
            return {
                "patient": patient,
                "analysis": {
                    "bmi": {"value": bmi_value, "status": bmi_status, "description": bmi_desc},
                    "body_fat": {"status": body_fat_status, "description": body_fat_desc},
                    "blood_pressure": {"status": bp_status, "description": bp_desc},
                    "glucose": {"status": glucose_status, "description": glucose_desc},
                    "overall": overall_status
                },
                "recommendations": recommendations,
                "voice_message": voice_message,
                "success": True
            }
            
        except Exception as e:
            return {"error": f"Erro na análise: {str(e)}"}
    
    def _generate_recommendations(self, bmi_status, body_fat_status, bp_status, glucose_status) -> list:
        # Gera recomendações personalizadas baseadas nos status
        recommendations = []
        
        if bmi_status in [HealthStatus.POOR, HealthStatus.CRITICAL]:
            recommendations.append("💪 Consulte um nutricionista para plano alimentar adequado")
        
        if body_fat_status in [HealthStatus.POOR, HealthStatus.CRITICAL]:
            recommendations.append("🏃‍♂️ Aumente a atividade física e reduza gordura saturada")
        elif body_fat_status == HealthStatus.MODERATE:
            recommendations.append("💪 Mantenha exercícios regulares para melhorar composição corporal")
        
        if bp_status in [HealthStatus.MODERATE, HealthStatus.POOR, HealthStatus.CRITICAL]:
            recommendations.append("🧂 Reduza consumo de sal e pratique exercícios regularmente")
        
        if glucose_status in [HealthStatus.MODERATE, HealthStatus.POOR, HealthStatus.CRITICAL]:
            recommendations.append("🍭 Controle ingestão de açúcares e carboidratos refinados")
        
        # Se tudo está excelente ou apenas moderado na gordura corporal
        excellent_count = sum(1 for status in [bmi_status, body_fat_status, bp_status, glucose_status] 
                            if status == HealthStatus.EXCELLENT)
        
        if excellent_count >= 3 and body_fat_status in [HealthStatus.GOOD, HealthStatus.MODERATE]:
            recommendations.append("🎉 Parabéns! Sua saúde está muito boa! Continue assim!")
        elif all(status in [HealthStatus.EXCELLENT, HealthStatus.GOOD] 
                for status in [bmi_status, bp_status, glucose_status]):
            recommendations.append("⭐ Excelente saúde geral! Mantenha seus bons hábitos!")
        
        return recommendations if recommendations else ["📝 Continue monitorando sua saúde regularmente"]
    
    def _generate_voice_message(self, name: str, overall_status: HealthStatus, recommendations: list) -> str:
        # Gera mensagem para sintetizador de voz
        status_messages = {
            HealthStatus.EXCELLENT: f"Parabéns {name}! Sua saúde está excelente!",
            HealthStatus.GOOD: f"Olá {name}, sua saúde está boa!",
            HealthStatus.MODERATE: f"Atenção {name}, alguns cuidados são necessários.",
            HealthStatus.POOR: f"Alerta {name}, sua saúde requer atenção médica.",
            HealthStatus.CRITICAL: f"URGENTE {name}! Procure atendimento médico imediatamente!"
        }
        
        message = status_messages.get(overall_status, f"Olá {name}, aqui está sua análise.")
        
        if recommendations:
            # Remove emojis para a mensagem de voz
            clean_recommendations = [rec.replace('💪', '').replace('🏃‍♂️', '').replace('🧂', '')
                                   .replace('🍭', '').replace('🎉', '').replace('⭐', '').replace('📝', '').strip()
                                   for rec in recommendations[:2]]
            message += " Recomendações: " + ". ".join(clean_recommendations)
        
        return message