import tkinter as tk
from tkinter import ttk, messagebox
import threading
from controllers.health_controller import HealthController
from assets.styles import apply_styles

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.controller = HealthController()
        self.setup_window()
        apply_styles()
        self.create_widgets()
    
    def setup_window(self):
        self.root.title("GomuHealth Monitor - Sistema de Análise de Saúde")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f8ff')
        
        # Centralizar janela
        self.root.eval('tk::PlaceWindow . center')
    
    def create_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_label = ttk.Label(
            main_frame, 
            text="🏥 GomuHealth Monitor", 
            font=('Arial', 20, 'bold'),
            foreground='#2c3e50'
        )
        title_label.pack(pady=(0, 20))
        
        # Frame de entrada de dados
        input_frame = ttk.LabelFrame(main_frame, text="Dados do Paciente", padding="15")
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Campos de entrada
        self.create_input_fields(input_frame)
        
        # Botão de análise
        analyze_btn = ttk.Button(
            main_frame, 
            text="🔍 Analisar Saúde", 
            command=self.analyze_health,
            style='Accent.TButton'
        )
        analyze_btn.pack(pady=10)
        
        # Frame de resultados
        self.result_frame = ttk.LabelFrame(main_frame, text="Resultados da Análise", padding="15")
        self.result_frame.pack(fill=tk.BOTH, expand=True)
        
        # Área de texto para resultados
        self.result_text = tk.Text(
            self.result_frame, 
            height=15, 
            wrap=tk.WORD, 
            font=('Arial', 10),
            state=tk.DISABLED
        )
        
        scrollbar = ttk.Scrollbar(self.result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_input_fields(self, parent):
        # Grid para campos de entrada
        row = 0
        
        # Nome
        ttk.Label(parent, text="Nome:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(parent, width=30)
        self.name_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 20))
        
        # Idade
        ttk.Label(parent, text="Idade:").grid(row=row, column=2, sticky=tk.W, pady=5)
        self.age_entry = ttk.Entry(parent, width=10)
        self.age_entry.grid(row=row, column=3, sticky=tk.W, pady=5)
        row += 1
        
        # Gênero
        ttk.Label(parent, text="Gênero:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.gender_var = tk.StringVar(value="male")
        ttk.Radiobutton(parent, text="Masculino", variable=self.gender_var, value="male").grid(row=row, column=1, sticky=tk.W)
        ttk.Radiobutton(parent, text="Feminino", variable=self.gender_var, value="female").grid(row=row, column=1, sticky=tk.W, padx=(100, 0))
        
        # Altura
        ttk.Label(parent, text="Altura (m):").grid(row=row, column=2, sticky=tk.W, pady=5)
        self.height_entry = ttk.Entry(parent, width=10)
        self.height_entry.insert(0, "1.70")
        self.height_entry.grid(row=row, column=3, sticky=tk.W, pady=5)
        row += 1
        
        # Separador
        ttk.Separator(parent, orient=tk.HORIZONTAL).grid(row=row, column=0, columnspan=4, sticky=tk.EW, pady=10)
        row += 1
        
        # Peso
        ttk.Label(parent, text="Peso (kg):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.weight_entry = ttk.Entry(parent, width=15)
        self.weight_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 20))
        
        # Gordura Corporal
        ttk.Label(parent, text="Gordura Corporal (%):").grid(row=row, column=2, sticky=tk.W, pady=5)
        self.body_fat_entry = ttk.Entry(parent, width=15)
        self.body_fat_entry.grid(row=row, column=3, sticky=tk.W, pady=5)
        row += 1
        
        # Pressão Arterial
        ttk.Label(parent, text="Pressão Arterial:").grid(row=row, column=0, sticky=tk.W, pady=5)
        pressure_frame = ttk.Frame(parent)
        pressure_frame.grid(row=row, column=1, columnspan=3, sticky=tk.W, pady=5)
        
        self.systolic_entry = ttk.Entry(pressure_frame, width=8)
        self.systolic_entry.pack(side=tk.LEFT)
        ttk.Label(pressure_frame, text="/").pack(side=tk.LEFT, padx=5)
        self.diastolic_entry = ttk.Entry(pressure_frame, width=8)
        self.diastolic_entry.pack(side=tk.LEFT)
        ttk.Label(pressure_frame, text="mmHg").pack(side=tk.LEFT, padx=(10, 0))
        row += 1
        
        # Glicose
        ttk.Label(parent, text="Glicose (mg/dL):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.glucose_entry = ttk.Entry(parent, width=15)
        self.glucose_entry.grid(row=row, column=1, sticky=tk.W, pady=5, padx=(10, 20))
        row += 1
    
    def analyze_health(self):
        # Analisa a saúde do paciente
        try:
            # Coleta dados
            patient_data = {
                'name': self.name_entry.get().strip(),
                'age': int(self.age_entry.get()),
                'weight': float(self.weight_entry.get()),
                'body_fat': float(self.body_fat_entry.get()),
                'systolic_pressure': int(self.systolic_entry.get()),
                'diastolic_pressure': int(self.diastolic_entry.get()),
                'glucose_level': float(self.glucose_entry.get()),
                'gender': self.gender_var.get(),
                'height': float(self.height_entry.get())
            }
            
            # Realiza análise em thread separada para não travar a interface
            thread = threading.Thread(target=self._perform_analysis, args=(patient_data,))
            thread.daemon = True
            thread.start()
            
        except ValueError as e:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos com valores válidos.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {str(e)}")
    
    def _perform_analysis(self, patient_data):
        # Executa análise e atualiza interface na thread principal
        result = self.controller.analyze_patient(patient_data)
        
        # Atualiza interface na thread principal
        self.root.after(0, self._display_results, result)
    
    def _display_results(self, result):
        # Exibe resultados na interface
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        
        if result.get("error"):
            self.result_text.insert(tk.END, f"❌ Erro: {result['error']}")
        else:
            analysis = result["analysis"]
            patient = result["patient"]
            
            # Cabeçalho
            self.result_text.insert(tk.END, f"📊 ANÁLISE COMPLETA - {patient.name}\n")
            self.result_text.insert(tk.END, "=" * 50 + "\n\n")
            
            # IMC
            bmi_info = analysis["bmi"]
            self.result_text.insert(tk.END, f"📏 IMC: {bmi_info['value']:.1f}\n")
            self.result_text.insert(tk.END, f"Status: {bmi_info['status'].value} - {bmi_info['description']}\n\n")
            
            # Gordura Corporal
            body_fat_info = analysis["body_fat"]
            self.result_text.insert(tk.END, f"💪 Gordura Corporal: {patient.body_fat}%\n")
            self.result_text.insert(tk.END, f"Status: {body_fat_info['status'].value} - {body_fat_info['description']}\n\n")
            
            # Pressão Arterial
            bp_info = analysis["blood_pressure"]
            self.result_text.insert(tk.END, f"🫀 Pressão Arterial: {patient.systolic_pressure}/{patient.diastolic_pressure} mmHg\n")
            self.result_text.insert(tk.END, f"Status: {bp_info['status'].value}\n")
            self.result_text.insert(tk.END, f"Descrição: {bp_info['description']}\n\n")
            
            # Glicose
            glucose_info = analysis["glucose"]
            self.result_text.insert(tk.END, f"🩸 Glicose: {patient.glucose_level} mg/dL\n")
            self.result_text.insert(tk.END, f"Status: {glucose_info['status'].value} - {glucose_info['description']}\n\n")
            
            # Status Geral
            overall = analysis["overall"]
            self.result_text.insert(tk.END, f"⭐ STATUS GERAL: {overall.value}\n\n")
            
            # Recomendações
            self.result_text.insert(tk.END, "💡 RECOMENDAÇÕES:\n")
            for i, recommendation in enumerate(result["recommendations"], 1):
                self.result_text.insert(tk.END, f"{i}. {recommendation}\n")
            
            # Mensagem de voz
            self.result_text.insert(tk.END, f"\n🎤 Mensagem GomuClock: \"{result['voice_message']}\"\n")
            
            # Colorir texto baseado no status geral
            self._colorize_results(overall)
        
        self.result_text.config(state=tk.DISABLED)
    
    def _colorize_results(self, overall_status):
        # Coloriza o texto baseado no status geral
        color_map = {
            'Excelente': 'green',
            'Bom': 'blue', 
            'Moderado': 'orange',
            'Ruim': 'red',
            'Crítico': 'darkred'
        }
        
        # Encontrar posições do status geral
        start_pos = self.result_text.search("STATUS GERAL:", "1.0", tk.END)
        if start_pos:
            end_pos = self.result_text.search("\n", start_pos, tk.END)
            if end_pos:
                self.result_text.tag_add("overall", start_pos, end_pos)
                self.result_text.tag_config("overall", 
                                          foreground=color_map.get(overall_status.value, 'black'),
                                          font=('Arial', 11, 'bold'))