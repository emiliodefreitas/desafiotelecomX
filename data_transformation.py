import pandas as pd
import json

try:
    # Carregar o dataset limpo
    df = pd.read_csv('/home/ubuntu/TelecomX_Data_Clean.csv')
    
    # 1. Mapeamento de Tradução de Colunas
    col_translation = {
        'customerID': 'ID_Cliente',
        'Churn': 'Evasao',
        'gender': 'Genero',
        'SeniorCitizen': 'Idoso',
        'Partner': 'Parceiro',
        'Dependents': 'Dependentes',
        'tenure': 'Meses_Contrato',
        'PhoneService': 'Servico_Telefone',
        'MultipleLines': 'Multiplas_Linhas',
        'InternetService': 'Servico_Internet',
        'OnlineSecurity': 'Seguranca_Online',
        'OnlineBackup': 'Backup_Online',
        'DeviceProtection': 'Protecao_Dispositivo',
        'TechSupport': 'Suporte_Tecnico',
        'StreamingTV': 'Streaming_TV',
        'StreamingMovies': 'Streaming_Filmes',
        'Contract': 'Contrato',
        'PaperlessBilling': 'Fatura_Digital',
        'PaymentMethod': 'Metodo_Pagamento',
        'MonthlyCharges': 'Cobranca_Mensal',
        'Contas_Diarias': 'Cobranca_Diaria',
        'TotalCharges': 'Cobranca_Total'
    }
    
    df = df.rename(columns=col_translation)
    
    # 2. Tradução de Categorias e Binarização
    # Mapeamento Sim/Não para 1/0
    binary_map = {'Yes': 1, 'No': 0, 'Female': 1, 'Male': 0}
    
    # Colunas que são puramente Sim/Não ou Gênero
    binary_cols = ['Evasao', 'Genero', 'Parceiro', 'Dependentes', 'Servico_Telefone', 'Fatura_Digital']
    for col in binary_cols:
        df[col] = df[col].map(binary_map)
        
    # Tradução de outras categorias
    category_translations = {
        'Multiplas_Linhas': {'No phone service': 'Sem servico de telefone', 'No': 'Nao', 'Yes': 'Sim'},
        'Servico_Internet': {'DSL': 'DSL', 'Fiber optic': 'Fibra otica', 'No': 'Nao'},
        'Seguranca_Online': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Backup_Online': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Protecao_Dispositivo': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Suporte_Tecnico': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Streaming_TV': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Streaming_Filmes': {'No internet service': 'Sem servico de internet', 'No': 'Nao', 'Yes': 'Sim'},
        'Contrato': {'Month-to-month': 'Mensal', 'One year': 'Anual', 'Two year': 'Bienal'},
        'Metodo_Pagamento': {
            'Electronic check': 'Cheque eletronico',
            'Mailed check': 'Cheque enviado',
            'Bank transfer (automatic)': 'Transferencia bancaria (automatica)',
            'Credit card (automatic)': 'Cartao de credito (automatico)'
        }
    }
    
    for col, mapping in category_translations.items():
        df[col] = df[col].replace(mapping)
        
    # Salvar o dataset transformado
    df.to_csv('/home/ubuntu/TelecomX_Data_Final.csv', index=False)
    
    # Salvar em JSON
    final_json = df.to_dict(orient='records')
    with open('/home/ubuntu/TelecomX_Data_Final.json', 'w') as f:
        json.dump(final_json, f, indent=4, ensure_ascii=False)
        
    print("Transformação e padronização concluídas.")
    print(df.head())

except Exception as e:
    print(f"Erro: {e}")
