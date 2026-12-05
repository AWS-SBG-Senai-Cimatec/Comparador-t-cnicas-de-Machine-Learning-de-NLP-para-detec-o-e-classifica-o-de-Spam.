import pandas as pd
import json
from pathlib import Path

CAMINHO_CSV = "data/raw/phishing_email.csv"
CAMINHO_RELATORIO = "reports/qualidade-dados.json"

def normalizar_texto(df):
    return df["text_combined"].fillna("").str.strip().str.lower()

def ler_dados():
    
    df = pd.read_csv(CAMINHO_CSV, keep_default_na=False)

    if list(df.columns) != ["text_combined", "label"]:
        raise ValueError("Colunas do CSV inválidas.")

    if not df["label"].isin([0, 1]).all():
        raise ValueError("Rótulos inválidos no CSV.")

    df["id"] = df.index
    df["origem"] = CAMINHO_CSV
    return df

def contar_dados(df):
    
    texto = normalizar_texto(df)
    classes = df["label"].value_counts()
    conflitos = df.groupby(texto)["label"].nunique()

    return {
        "total": len(df),
        "classe_0": int(classes.get(0, 0)),
        "classe_1": int(classes.get(1, 0)),
        "vazios": int((texto == "").sum()),
        "duplicatas": int(texto.duplicated().sum()),
        "grupos_conflitantes": int((conflitos > 1).sum())
    }

def limpar_dados(df):
    
    df = df.copy()
    df["texto_normalizado"] = normalizar_texto(df)
    df = df[df["texto_normalizado"] != ""]
    conflitos = df.groupby("texto_normalizado")["label"].transform("nunique")

    df = df[conflitos == 1]
    df = df.drop_duplicates(subset="texto_normalizado")
    return df.drop(columns="texto_normalizado")


if __name__ == "__main__":
    dados = ler_dados()
    antes = contar_dados(dados)

    dados_limpos = limpar_dados(dados)
    depois = contar_dados(dados_limpos)

    relatorio = {
        "antes": antes,
        "depois": depois,
        "registros_removidos": antes["total"] - depois["total"],
    }

    Path("reports").mkdir(exist_ok=True)

    with open(CAMINHO_RELATORIO, "w", encoding="utf-8") as arquivo:
        json.dump(relatorio, arquivo, indent=4, ensure_ascii=False)

    print("Antes da limpeza:", antes)
    print("Depois da limpeza:", depois)