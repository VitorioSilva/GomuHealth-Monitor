class InputValidator:    
    @staticmethod
    def validate_patient_data(data: dict) -> bool:
        # Valida todos os dados do paciente
        try:
            # Verifica campos obrigatórios
            required_fields = ['name', 'age', 'weight', 'body_fat', 
                             'systolic_pressure', 'diastolic_pressure', 'glucose_level']
            
            for field in required_fields:
                if field not in data or not str(data[field]).strip():
                    return False
            
            # Validações específicas
            if not InputValidator.validate_age(int(data['age'])):
                return False
            
            if not InputValidator.validate_weight(float(data['weight'])):
                return False
            
            if not InputValidator.validate_body_fat(float(data['body_fat'])):
                return False
            
            if not InputValidator.validate_blood_pressure(int(data['systolic_pressure']), int(data['diastolic_pressure'])):
                return False
            
            if not InputValidator.validate_glucose(float(data['glucose_level'])):
                return False
            
            if 'height' in data and not InputValidator.validate_height(float(data['height'])):
                return False
            
            return True
            
        except (ValueError, TypeError, KeyError) as e:
            print(f"Erro de validação: {e}")
            return False
    
    @staticmethod
    def validate_age(age):
        return 0 < age <= 150
    
    @staticmethod
    def validate_weight(weight):
        return 10 <= weight <= 300
    
    @staticmethod
    def validate_body_fat(body_fat):
        return 0 <= body_fat <= 60
    
    @staticmethod
    def validate_blood_pressure(systolic, diastolic):
        return (50 <= systolic <= 300 and 30 <= diastolic <= 200 and systolic > diastolic)
    
    @staticmethod
    def validate_glucose(glucose):
        return 20 <= glucose <= 1000
    
    @staticmethod
    def validate_height(height):
        return 0.5 <= height <= 2.5