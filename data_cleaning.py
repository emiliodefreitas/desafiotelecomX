import pandas as pd
import json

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

def clean_data(df):
    report = []
    
    # 1. Corrigir TotalCharges (converter para numérico, preencher vazios com 0 onde tenure é 0)
    initial_empty_total = (df['TotalCharges'] == ' ').sum()
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df.loc[df['tenure'] == 0, 'TotalCharges'] = df.loc[df['tenure'] == 0, 'TotalCharges'].fillna(0)
    report.append(f"TotalCharges: {initial_empty_total} valores vazios convertidos para 0 (onde tenure=0).")
    
    # 2. Corrigir Churn vazio (remover linhas ou preencher? Como são 224 linhas de 7267, vamos remover para não afetar a análise de churn)
    initial_empty_churn = (df['Churn'] == '').sum()
    df = df[df['Churn'] != ''].copy()
    report.append(f"Churn: {initial_empty_churn} linhas com valor vazio removidas.")
    
    # 3. Padronização de categorias (se houvesse 'yes' vs 'Yes', etc. - mas parecem ok)
    # Vamos garantir que não há espaços extras
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
    
    return df, report

try:
    with open('/home/ubuntu/upload/TelecomX_Data.json', 'r') as f:
        data = json.load(f)
    
    df_raw = flatten_json(data)
    df_clean, cleaning_report = clean_data(df_raw)
    
    # Salvar o dataset limpo
    df_clean.to_csv('/home/ubuntu/TelecomX_Data_Clean.csv', index=False)
    
    # Salvar em JSON também (formato original achatado)
    clean_json = df_clean.to_dict(orient='records')
    with open('/home/ubuntu/TelecomX_Data_Clean.json', 'w') as f:
        json.dump(clean_json, f, indent=4)
        
    print("Limpeza concluída com sucesso.")
    for line in cleaning_report:
        print(f"- {line}")
    print(f"Dataset final: {df_clean.shape[0]} linhas e {df_clean.shape[1]} colunas.")

except Exception as e:
    print(f"Erro: {e}")
