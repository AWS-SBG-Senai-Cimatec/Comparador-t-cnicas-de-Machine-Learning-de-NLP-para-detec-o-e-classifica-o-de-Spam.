# Inspecionar uma tabela fictícia

# Leia data/exemplos/mensagens_didaticas.csv e conte linhas, classes e ausências.
# Entre textos não vazios, conte repetições além da primeira com strip/lower.

# Conferir:
# 6 linhas, classes legitima=3/phishing=3, 1 texto vazio e 1 repetição.
# Essa tabela é apenas didática e fica fora das métricas do comparador. 

import pandas as pd

def inspecionar_tabela():

    df = pd.read_csv("data/exemplos/mensagens_didaticas.csv")
    cont_linhas = len(df)
    cont_classes = df["rotulo"].value_counts()

    texto_limpo = df["texto"].fillna("").astype(str).str.strip().str.lower()
    cont_ausencias = (texto_limpo == "").sum()
    
    textos_nao_vazios = texto_limpo[texto_limpo != ""]
    repeticoes = textos_nao_vazios.duplicated().sum()

    print(f"Total de linhas: {cont_linhas}")
    print(f"\nContagem das classes: {cont_classes}")
    print(f"\nTextos vazios (ausências): {cont_ausencias}")
    print(f"Repetições além da primeira: {repeticoes}")

if __name__ == "__main__":
    inspecionar_tabela()