import pandas as pd
import json

try:
    # Carregar o dataset limpo gerado anteriormente
    df = pd.read_csv('/home/ubuntu/TelecomX_Data_Clean.csv')
    
    # Calcular a coluna Contas_Diarias (Faturamento Mensal / 30 dias)
    # Arredondando para 2 casas decimais para manter a consistência financeira
    df['Contas_Diarias'] = (df['MonthlyCharges'] / 30).round(2)
    
    # Reordenar as colunas para que Contas_Diarias fique próxima a MonthlyCharges para facilitar a visualização
    cols = list(df.columns)
    monthly_idx = cols.index('MonthlyCharges')
    cols.insert(monthly_idx + 1, cols.pop(cols.index('Contas_Diarias')))
    df = df[cols]
    
    # Salvar o dataset atualizado em CSV
    df.to_csv('/home/ubuntu/TelecomX_Data_Clean.csv', index=False)
    
    # Salvar o dataset atualizado em JSON
    clean_json = df.to_dict(orient='records')
    with open('/home/ubuntu/TelecomX_Data_Clean.json', 'w') as f:
        json.dump(clean_json, f, indent=4)
        
    print("Cálculo da coluna 'Contas_Diarias' concluído com sucesso.")
    print(df[['MonthlyCharges', 'Contas_Diarias']].head())

except Exception as e:
    print(f"Erro: {e}")
