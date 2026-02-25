import nbformat as nbf

# Criar um novo notebook
nb = nbf.v4.new_notebook()

# 1. Título e Introdução
intro_text = """# Desafio de Análise de Evasão de Clientes (Churn) - TelecomX

## 1. Introdução
O objetivo desta análise é investigar o fenômeno de evasão de clientes (Churn) na TelecomX. A evasão ocorre quando um cliente deixa de utilizar os serviços da empresa, o que impacta diretamente a receita e o crescimento do negócio. Através da limpeza, tratamento e análise exploratória dos dados, buscamos identificar padrões e fatores que influenciam o comportamento de cancelamento, fornecendo insights para estratégias de retenção."""

# 2. Limpeza e Tratamento de Dados
cleaning_text = """## 2. Limpeza e Tratamento de Dados
Nesta etapa, os dados brutos em formato JSON foram importados, achatados e submetidos a um rigoroso processo de limpeza para garantir a qualidade da análise.

### Passos realizados:
1. **Importação e Achatamento**: O arquivo JSON aninhado foi convertido em um DataFrame tabular.
2. **Tratamento de Valores Ausentes**:
   - Na coluna `TotalCharges`, identificamos valores em branco para clientes com `tenure` igual a 0. Estes foram corrigidos para 0.
   - Na coluna `Churn`, 224 registros com valores vazios foram removidos para evitar distorções.
3. **Criação de Novas Variáveis**: Adicionamos a coluna `Contas_Diarias` (Cobranca_Diaria) para uma visão mais granular do faturamento mensal.
4. **Padronização e Tradução**:
   - Colunas e categorias foram traduzidas para o português.
   - Variáveis categóricas binárias (Sim/Não, Gênero) foram convertidas para formato numérico (1/0).
5. **Seleção de Variáveis**: A coluna `ID_Cliente` foi removida, pois identificadores únicos não possuem valor preditivo.
6. **Codificação de Variáveis Categóricas**: Aplicamos **One-Hot Encoding** para transformar variáveis categóricas com múltiplas classes em colunas numéricas binárias."""

cleaning_code = """import pandas as pd
import json
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from imblearn.over_sampling import SMOTE

# Configurações de visualização
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Função para achatar o JSON
def flatten_json(data):
    flattened_data = []
    for entry in data:
        row = {
            'customerID': entry.get('customerID'),
            'Churn': entry.get('Churn'),
            'gender': entry.get('customer', {}).get('gender'),
            'SeniorCitizen': entry.get('customer', {}).get('SeniorCitizen'),
            'Partner': entry.get('customer', {}).get('Partner'),
            'Dependents': entry.get('customer', {}).get('Dependents'),
            'tenure': entry.get('customer', {}).get('tenure'),
            'PhoneService': entry.get('phone', {}).get('PhoneService'),
            'MultipleLines': entry.get('phone', {}).get('MultipleLines'),
            'InternetService': entry.get('internet', {}).get('InternetService'),
            'OnlineSecurity': entry.get('internet', {}).get('OnlineSecurity'),
            'OnlineBackup': entry.get('internet', {}).get('OnlineBackup'),
            'DeviceProtection': entry.get('internet', {}).get('DeviceProtection'),
            'TechSupport': entry.get('internet', {}).get('TechSupport'),
            'StreamingTV': entry.get('internet', {}).get('StreamingTV'),
            'StreamingMovies': entry.get('internet', {}).get('StreamingMovies'),
            'Contract': entry.get('account', {}).get('Contract'),
            'PaperlessBilling': entry.get('account', {}).get('PaperlessBilling'),
            'PaymentMethod': entry.get('account', {}).get('PaymentMethod'),
            'MonthlyCharges': entry.get('account', {}).get('Charges', {}).get('Monthly'),
            'TotalCharges': entry.get('account', {}).get('Charges', {}).get('Total')
        }
        flattened_data.append(row)
    return pd.DataFrame(flattened_data)

# Carregar dados
with open('/home/ubuntu/upload/TelecomX_Data.json', 'r') as f:
    data = json.load(f)

df = flatten_json(data)

# Limpeza
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df.loc[df['tenure'] == 0, 'TotalCharges'] = 0
df = df[df['Churn'] != ''].copy()

# Novas Variáveis
df['Contas_Diarias'] = (df['MonthlyCharges'] / 30).round(2)

# Tradução e Padronização
col_map = {
    'customerID': 'ID_Cliente', 'Churn': 'Evasao', 'gender': 'Genero', 'SeniorCitizen': 'Idoso',
    'Partner': 'Parceiro', 'Dependents': 'Dependentes', 'tenure': 'Meses_Contrato',
    'PhoneService': 'Servico_Telefone', 'MultipleLines': 'Multiplas_Linhas',
    'InternetService': 'Servico_Internet', 'OnlineSecurity': 'Seguranca_Online',
    'OnlineBackup': 'Backup_Online', 'DeviceProtection': 'Protecao_Dispositivo',
    'TechSupport': 'Suporte_Tecnico', 'StreamingTV': 'Streaming_TV',
    'StreamingMovies': 'Streaming_Filmes', 'Contract': 'Contrato',
    'PaperlessBilling': 'Fatura_Digital', 'PaymentMethod': 'Metodo_Pagamento',
    'MonthlyCharges': 'Cobranca_Mensal', 'Contas_Diarias': 'Cobranca_Diaria',
    'TotalCharges': 'Cobranca_Total'
}
df = df.rename(columns=col_map)

binary_map = {'Yes': 1, 'No': 0, 'Female': 1, 'Male': 0}
for col in ['Evasao', 'Genero', 'Parceiro', 'Dependentes', 'Servico_Telefone', 'Fatura_Digital']:
    df[col] = df[col].map(binary_map)

# Dataset para modelagem
df_model = df.drop(columns=['ID_Cliente'])
categorical_cols = ['Multiplas_Linhas', 'Servico_Internet', 'Seguranca_Online', 
                    'Backup_Online', 'Protecao_Dispositivo', 'Suporte_Tecnico', 
                    'Streaming_TV', 'Streaming_Filmes', 'Contrato', 'Metodo_Pagamento']
df_final = pd.get_dummies(df_model, columns=categorical_cols)

print(f"Dataset limpo e transformado: {df_final.shape[0]} linhas e {df_final.shape[1]} colunas.")"""

# 3. Análise Exploratória de Dados (EDA)
eda_text = """## 3. Análise Exploratória de Dados (EDA)
Nesta seção, investigamos as relações entre as variáveis e o impacto na evasão."""

eda_code = """# 3.1. Matriz de Correlação
plt.figure(figsize=(12, 10))
corr_matrix = df_model.corr(numeric_only=True)
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlação das Variáveis Numéricas')
plt.show()

# 3.2. Análise Bivariada: Tempo de Contrato x Evasão
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Evasao', y='Meses_Contrato', palette='viridis')
plt.title('Tempo de Contrato vs Evasão')
plt.xlabel('Evasão (0 = Não, 1 = Sim)')
plt.ylabel('Meses de Contrato')
plt.show()"""

# 4. Preparação para Modelagem
prep_text = """## 4. Preparação para Modelagem
Aqui realizamos a divisão treino/teste, normalização e balanceamento com SMOTE."""

prep_code = """# 4.1. Divisão Treino e Teste (80/20)
X = df_final.drop(columns=['Evasao'])
y = df_final['Evasao']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 4.2. Normalização (StandardScaler)
scaler = StandardScaler()
num_vars = ['Meses_Contrato', 'Cobranca_Mensal', 'Cobranca_Total', 'Cobranca_Diaria']
X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()
X_train_scaled[num_vars] = scaler.fit_transform(X_train[num_vars])
X_test_scaled[num_vars] = scaler.transform(X_test[num_vars])

# 4.3. Balanceamento (SMOTE) no Treino
smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train_scaled, y_train)

print(f"Treino balanceado: {X_train_res.shape[0]} amostras")"""

# 5. Modelagem e Avaliação
model_text = """## 5. Modelagem e Avaliação
Implementamos dois modelos: **Regressão Logística** e **Random Forest**."""

model_code = """# 5.1. Modelo 1: Regressão Logística
lr_model = LogisticRegression(max_iter=1000)
lr_model.fit(X_train_res, y_train_res)
y_pred_lr = lr_model.predict(X_test_scaled)

print("--- Regressão Logística ---")
print(f"Acurácia: {accuracy_score(y_test, y_pred_lr):.4f}")
print(classification_report(y_test, y_pred_lr))

# 5.2. Modelo 2: Random Forest
rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train_res, y_train_res)
y_pred_rf = rf_model.predict(X_test_scaled)

print("\\n--- Random Forest ---")
print(f"Acurácia: {accuracy_score(y_test, y_pred_rf):.4f}")
print(classification_report(y_test, y_pred_rf))"""

# 6. Análise de Importância das Variáveis
importance_text = """## 6. Análise de Importância das Variáveis
Investigamos quais fatores mais influenciam a evasão de clientes em ambos os modelos."""

importance_code = """# 6.1. Coeficientes da Regressão Logística
feature_names = X.columns
lr_coeffs = pd.DataFrame({'Variável': feature_names, 'Coeficiente': lr_model.coef_[0]})
lr_coeffs['Abs_Coeficiente'] = lr_coeffs['Coeficiente'].abs()
lr_coeffs = lr_coeffs.sort_values(by='Abs_Coeficiente', ascending=False)

plt.figure(figsize=(10, 8))
sns.barplot(data=lr_coeffs.head(15), x='Coeficiente', y='Variável', palette='coolwarm')
plt.title('Top 15 Variáveis - Coeficientes da Regressão Logística')
plt.show()

# 6.2. Importância de Atributos - Random Forest
rf_importance = pd.DataFrame({'Variável': feature_names, 'Importância': rf_model.feature_importances_})
rf_importance = rf_importance.sort_values(by='Importância', ascending=False)

plt.figure(figsize=(10, 8))
sns.barplot(data=rf_importance.head(15), x='Importância', y='Variável', palette='viridis')
plt.title('Top 15 Variáveis - Importância no Random Forest')
plt.show()"""

# 7. Relatório Final e Estratégias de Retenção
final_report_text = """## 7. Relatório Final e Estratégias de Retenção

### Principais Fatores que Influenciam a Evasão
Com base na análise dos modelos, os fatores mais críticos são:
1. **Tipo de Contrato**: Clientes com contratos "Mensal" (Month-to-month) têm uma probabilidade drasticamente maior de evasão em comparação com contratos anuais ou bienais.
2. **Tempo de Contrato (Tenure)**: Quanto menor o tempo de casa, maior o risco. A curva de aprendizado e fidelização inicial é o período mais sensível.
3. **Custo Mensal e Diário**: Valores elevados de fatura estão diretamente ligados ao cancelamento, sugerindo sensibilidade ao preço.
4. **Serviço de Internet**: Clientes com Fibra Ótica apresentam taxas de evasão mais altas, o que pode indicar problemas de qualidade ou custo elevado deste serviço específico.
5. **Método de Pagamento**: Pagamentos via Cheque Eletrônico estão associados a maior churn.

### Estratégias de Retenção Propostas
1. **Migração de Contrato**: Criar incentivos financeiros (descontos) para que clientes em contratos mensais migrem para planos anuais.
2. **Programa de Onboarding**: Implementar uma régua de relacionamento intensiva nos primeiros 6 meses de contrato para garantir a satisfação e o uso pleno dos serviços.
3. **Revisão da Oferta de Fibra**: Investigar a satisfação técnica dos clientes de fibra ótica e oferecer pacotes de suporte ou descontos temporários para evitar a saída.
4. **Incentivo ao Débito Automático**: Oferecer pequenos benefícios para clientes que migrarem do cheque eletrônico para métodos de pagamento automáticos, reduzindo o atrito de pagamento.
5. **Alertas de Uso/Custo**: Notificar proativamente clientes com faturas acima da média sobre planos mais adequados ao seu perfil, evitando o "choque da fatura"."""

# Adicionar células
nb.cells = [
    nbf.v4.new_markdown_cell(intro_text),
    nbf.v4.new_markdown_cell(cleaning_text),
    nbf.v4.new_code_cell(cleaning_code),
    nbf.v4.new_markdown_cell(eda_text),
    nbf.v4.new_code_cell(eda_code),
    nbf.v4.new_markdown_cell(prep_text),
    nbf.v4.new_code_cell(prep_code),
    nbf.v4.new_markdown_cell(model_text),
    nbf.v4.new_code_cell(model_code),
    nbf.v4.new_markdown_cell(importance_text),
    nbf.v4.new_code_cell(importance_code),
    nbf.v4.new_markdown_cell(final_report_text)
]

# Salvar
with open('/home/ubuntu/Desafio_TelecomX_Consolidado.ipynb', 'w') as f:
    nbf.write(nb, f)

print("Notebook finalizado com sucesso.")
