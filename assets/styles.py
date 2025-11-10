from tkinter import ttk

def apply_styles():
    # Aplica estilos personalizados à interface
    style = ttk.Style()
    
    # Configurar tema
    style.theme_use('clam')
    
    # Configurar cores
    style.configure('TFrame', background='#f0f8ff')
    style.configure('TLabel', background='#f0f8ff', font=('Arial', 10))
    style.configure('TButton', font=('Arial', 10))
    style.configure('TLabelframe', background='#f0f8ff', font=('Arial', 11, 'bold'))
    style.configure('TLabelframe.Label', background='#f0f8ff', font=('Arial', 11, 'bold'))
    
    # Botão de destaque
    style.configure('Accent.TButton', 
                   font=('Arial', 11, 'bold'),
                   foreground='white',
                   background='#3498db',
                   focuscolor='none')
    
    style.map('Accent.TButton',
             background=[('active', '#2980b9'),
                        ('pressed', '#21618c')])
    
    # Entradas de texto
    style.configure('TEntry', font=('Arial', 10))
    
    # Radiobuttons
    style.configure('TRadiobutton', background='#f0f8ff', font=('Arial', 10))