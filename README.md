# 🏥 GomuHealth Monitor

Sistema inteligente de análise de saúde para **monitoramento de pacientes hospitalares**.

---

## 📋 Sobre o Projeto

O **GomuHealth Monitor** é um programa desenvolvido em **Python**, com **interface gráfica**, que analisa os principais indicadores de saúde dos pacientes:

- Peso e IMC  
- Gordura Corporal  
- Pressão Arterial  
- Níveis de Glicose  

---

## 🚀 Como Usar

### 🧩 Pré-requisitos
- **Python 3.8** ou superior  
- Nenhuma instalação adicional necessária  

### ▶️ Execução
```bash
python main.py
```

### 🧍‍♂️ Preenchimento dos Dados
1. **Informações Pessoais:** Nome, idade, gênero e altura  
2. **Dados de Saúde:** Peso, gordura corporal, pressão arterial e glicose  
3. Clique em **“Analisar Saúde”** para obter os resultados  

---

## 📊 Parâmetros Analisados

### 🧮 IMC (Índice de Massa Corporal)
| Categoria | Faixa |
|------------|--------|
| Normal | 18.5 - 24.9 |
| Sobrepeso | 25 - 29.9 |
| Obesidade | ≥ 30 |

### ❤️ Pressão Arterial
| Categoria | Valor |
|------------|--------|
| Normal | < 120/80 mmHg |
| Elevada | 120–129 / < 80 mmHg |
| Hipertensão | ≥ 130/80 mmHg |

### 🍬 Glicose
| Categoria | Valor |
|------------|--------|
| Normal | < 100 mg/dL |
| Pré-diabetes | 100–125 mg/dL |
| Diabetes | ≥ 126 mg/dL |

---

## 🎯 Funcionalidades

✅ Análise completa de saúde  
✅ Classificação por status *(Excelente, Bom, Moderado, Ruim, Crítico)*  
✅ Recomendações personalizadas  
✅ Mensagens de voz integradas ao **GomuClock**  
✅ Interface gráfica intuitiva  
✅ Validação de dados de entrada  

---

## 🏗️ Estrutura do Projeto

```text
gomu_health/
├── main.py
├── models/          # Modelos de dados
├── controllers/     # Lógica de negócio
├── views/           # Interface gráfica
├── utils/           # Validações e funções auxiliares
└── assets/          # Recursos visuais e estilos
```

---

## 📝 Exemplo de Uso

### 🔹 Dados de Entrada
```text
Nome: João Silva
Idade: 35
Peso: 70 kg
Gordura Corporal: 18%
Pressão: 120/80 mmHg
Glicose: 95 mg/dL
```

### 🔹 Saída Esperada
```text
Status Geral: Excelente
Recomendações: Parabéns! Continue mantendo seus hábitos saudáveis!
```

---

## ⚠️ Aviso Legal

> Este software é destinado para **fins educacionais e de demonstração**.  
> Para diagnósticos médicos reais, **sempre consulte um profissional de saúde qualificado**.

---

Desenvolvido com ❤️ por **GomuHealth** — para auxiliar no monitoramento da saúde.