# Relatório de Limpeza e Análise de Dados - TelecomX

## 1. Introdução

Este relatório detalha o processo de limpeza, transformação e análise exploratória dos dados do arquivo `TelecomX_Data.json`. O objetivo foi preparar um conjunto de dados robusto para análises futuras e extrair insights iniciais sobre os fatores que influenciam a evasão de clientes.

## 2. Metodologia

A análise foi realizada em Python com as bibliotecas `pandas`, `matplotlib` e `seaborn`. As etapas incluíram:

1.  **Limpeza de Dados**: Identificação e correção de valores ausentes, inconsistências e erros de formatação.
2.  **Criação de Novas Variáveis**: Geração da coluna `Cobranca_Diaria` para uma análise mais granular.
3.  **Padronização e Transformação**: Tradução de colunas e categorias para o português e conversão de variáveis binárias para formato numérico (0/1).
4.  **Análise Exploratória**: Investigação da distribuição de variáveis numéricas em relação à evasão de clientes.

## 3. Problemas Identificados e Correções Aplicadas

*   **Coluna `TotalCharges`**: 11 valores em branco foram convertidos para `0` para clientes com `tenure` igual a 0, e a coluna foi convertida para o tipo numérico.
*   **Coluna `Churn`**: 224 linhas com valores vazios foram removidas para garantir a integridade da análise de evasão.
*   **Duplicidade**: Nenhuma linha ou ID de cliente duplicado foi encontrado.
*   **Padronização**: Espaços em branco extras foram removidos de todas as colunas de texto.

## 4. Resumo da Limpeza

O conjunto de dados original de 7267 entradas foi limpo, resultando em um dataset final com **7043 linhas e 21 colunas**.

## 5. Padronização e Transformação de Dados

### 5.1. Tradução e Renomeação de Colunas

Todas as colunas foram renomeadas para o português para maior clareza. (Ver tabela de mapeamento na seção 8.1 da versão anterior do relatório).

### 5.2. Binarização e Tradução de Categorias

Variáveis como `Evasao`, `Genero`, `Parceiro`, etc., foram convertidas para formato binário (1/0). Outras categorias textuais foram traduzidas para o português.

## 6. Novas Variáveis Criadas

### 6.1. Coluna `Cobranca_Diaria`

*   **Descrição**: Adicionada para fornecer uma visão granular do faturamento, calculada dividindo a `Cobranca_Mensal` por 30.

## 7. Análise da Distribuição de Variáveis Numéricas por Evasão

### 7.1. Insights das Estatísticas Descritivas

*   **Meses de Contrato**: Clientes que evadem têm, em média, um tempo de contrato significativamente menor (18 meses vs. 38 meses).
*   **Cobrança Mensal/Diária**: Clientes que evadem tendem a ter cobranças médias mais altas.
*   **Cobrança Total**: Clientes que evadem possuem uma cobrança total acumulada menor, consistente com seu menor tempo de permanência.

### 7.2. Visualizações

As visualizações confirmam os insights das estatísticas:

*   **Distribuição de Variáveis Numéricas por Evasão (KDE)**: ![Distribuição de Variáveis Numéricas por Evasão](https://private-us-east-1.manuscdn.com/sessionFile/6ODV2ntB5zMovpWuZjbJ8r/sandbox/1fBfBcBIjqDInPvBiB2qPw-images_1771701246332_na1fn_L2hvbWUvdWJ1bnR1L2Rpc3RyaWJ1aWNhb19udW1lcmljYQ.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvNk9EVjJudEI1ek1vdnBXdVpqYko4ci9zYW5kYm94LzFmQmZCY0JJanFESW5QdkJpQjJxUHctaW1hZ2VzXzE3NzE3MDEyNDYzMzJfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyUnBjM1J5YVdKMWFXTmhiMTl1ZFcxbGNtbGpZUS5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=WWxADAXQq8~vXTOR~IiPMxPceV~U4PpkgB-LUVV~2qhr9c8-BlNKo-ff7F8oRy59rRUjKR79gIs7SpwODZqf9ujlq~S-LIlfor2WRZzOlnZrk7x82n7yx-6YiCmKzTEsUBpieuo4Tytoyy1f308ujXu98oXtmLryfQstUl9aH3YDvi~mrfDA558bu~wsRhqLxXTEKIRMU5G3lLbWt1B57-yGfek37ka4Jl0ExabhEj2kDpRDxhEpamE0tP433CVwlrHdsLTDNu9SBAsREqxNFUkHwZikGdjLL4zRxKgbbQpqvQzEfXKawXUr~b3a4Iw721ojJkUEtuDmr4jpGM4ckA__)
*   **Boxplots de Variáveis Numéricas por Evasão**: ![Boxplots de Variáveis Numéricas por Evasão](https://private-us-east-1.manuscdn.com/sessionFile/6ODV2ntB5zMovpWuZjbJ8r/sandbox/1fBfBcBIjqDInPvBiB2qPw-images_1771701246332_na1fn_L2hvbWUvdWJ1bnR1L2JveHBsb3RfbnVtZXJpY28.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvNk9EVjJudEI1ek1vdnBXdVpqYko4ci9zYW5kYm94LzFmQmZCY0JJanFESW5QdkJpQjJxUHctaW1hZ2VzXzE3NzE3MDEyNDYzMzJfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwySnZlSEJzYjNSZmJuVnRaWEpwWTI4LnBuZyIsIkNvbmRpdGlvbiI6eyJEYXRlTGVzc1RoYW4iOnsiQVdTOkVwb2NoVGltZSI6MTc5ODc2MTYwMH19fV19&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=PbltAzYWtScxQTqhdT~vXvKyN0iqxsT4hREzJ7NC17B3Xgnc5z0bSI8VsEpe4CHJVDcIVCAZ91YWXNd0AbHNmR-5mqTFycjxyfJSDSRmyqHpb3w~v6SLcgw-GYbuaqZuYZyZ0EJZxOs0CO2ztqtKBVibrdQjX6dlKMwd8IltnQt0pNIM6zLvn1PluxWZD3OKAPyph4wmDdFq35YMS4oPnDgZZnUZN0v1r7TVAOGiGXH3ydp62wSxkRwK20OidEGSrreiNvlh--be9-SApK4AkBDPpcKo6ojTX0mBahzxTvMZb2MaBH68Q3-gv1Ly9ZP~PGXP1OtBuY~KD6aqVq~htg__)

## 8. Conclusão

O processo resultou em um conjunto de dados limpo, padronizado e enriquecido. A análise exploratória inicial revelou padrões claros que diferenciam clientes que evadem dos que não evadem, especialmente em relação ao tempo de contrato e ao valor das cobranças mensais. Estes insights são fundamentais para futuras modelagens preditivas.

## 9. Arquivos Gerados

*   `TelecomX_Data_Final.csv`: O conjunto de dados final, limpo e transformado.
*   `TelecomX_Data_Final.json`: Versão em JSON do dataset final.
*   `Relatorio_Limpeza_Dados_TelecomX.md`: Este relatório.
*   `distribuicao_numerica.png`: Gráfico de densidade da distribuição das variáveis numéricas.
*   `boxplot_numerico.png`: Boxplots comparativos das variáveis numéricas.
