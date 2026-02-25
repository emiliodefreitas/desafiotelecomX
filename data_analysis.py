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

try:
    with open('/home/ubuntu/upload/TelecomX_Data.json', 'r') as f:
        data = json.load(f)
    
    df = flatten_json(data)
    
    print("--- Informações Gerais ---")
    print(df.info())
    
    print("\n--- Primeiras 5 linhas ---")
    print(df.head())
    
    print("\n--- Valores Ausentes ---")
    print(df.isnull().sum())
    
    print("\n--- Duplicados ---")
    print(f"Total de linhas duplicadas: {df.duplicated().sum()}")
    print(f"Total de IDs duplicados: {df['customerID'].duplicated().sum()}")
    if df['customerID'].duplicated().sum() > 0:
        print("\nExemplos de IDs duplicados:")
        print(df[df['customerID'].duplicated(keep=False)].sort_values('customerID').head(10))
    
    print("\n--- Valores Únicos por Coluna (Categorias) ---")
    for col in df.select_dtypes(include=['object']).columns:
        if col != 'customerID' and col != 'TotalCharges':
            print(f"{col}: {df[col].unique()}")

    # Verificar TotalCharges que parece ser string mas deveria ser float
    print("\n--- Verificação de TotalCharges ---")
    total_charges_numeric = pd.to_numeric(df['TotalCharges'], errors='coerce')
    print(f"Valores não numéricos em TotalCharges: {total_charges_numeric.isna().sum()}")
    
    print("\n--- Verificação de Churn Vazio ---")
    print(f"Linhas com Churn vazio: {(df['Churn'] == '').sum()}")
    
    print("\n--- Verificação de Inconsistência de Tenure vs TotalCharges ---")
    # Se tenure é 0, TotalCharges deveria ser 0 ou vazio?
    print(f"Linhas com tenure 0: {(df['tenure'] == 0).sum()}")
    print(df[df['tenure'] == 0][['customerID', 'tenure', 'MonthlyCharges', 'TotalCharges']])

except Exception as e:
    print(f"Erro: {e}")
