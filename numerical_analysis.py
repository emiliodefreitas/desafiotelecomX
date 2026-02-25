import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configurações de estilo
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

try:
    # Carregar o dataset final
    df = pd.read_csv('/home/ubuntu/TelecomX_Data_Final.csv')
    
    # Variáveis numéricas para análise
    num_vars = ['Meses_Contrato', 'Cobranca_Mensal', 'Cobranca_Total', 'Cobranca_Diaria']
    
    # 1. Estatística Descritiva por Evasao
    stats = df.groupby('Evasao')[num_vars].describe().T
    stats.to_csv('/home/ubuntu/estatisticas_evasao.csv')
    print("Estatísticas descritivas geradas.")
    
    # 2. Geração de Visualizações
    # Criar uma figura com subplots para Histogramas/KDE
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    for i, var in enumerate(num_vars):
        sns.kdeplot(data=df, x=var, hue='Evasao', fill=True, common_norm=False, palette='viridis', ax=axes[i])
        axes[i].set_title(f'Distribuição de {var} por Evasão')
        axes[i].set_xlabel(var)
        axes[i].set_ylabel('Densidade')
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/distribuicao_numerica.png')
    plt.close()
    
    # Criar Boxplots para comparar medianas e outliers
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    axes = axes.flatten()
    
    for i, var in enumerate(num_vars):
        sns.boxplot(data=df, x='Evasao', y=var, palette='viridis', ax=axes[i])
        axes[i].set_title(f'Boxplot de {var} por Evasão')
        axes[i].set_xlabel('Evasão (0=Não, 1=Sim)')
        axes[i].set_ylabel(var)
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/boxplot_numerico.png')
    plt.close()
    
    print("Visualizações salvas com sucesso.")

except Exception as e:
    print(f"Erro: {e}")
