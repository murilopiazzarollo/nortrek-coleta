import requests
import pandas as pd
from datetime import datetime

TOKEN = "SEU_TOKEN"

url = "https://nortrek.carsten.com.br/api/RelPlacas.php"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

resp = requests.get(url, headers=headers)

dados = resp.json()

df_novo = pd.DataFrame(dados["data"])

df_novo["data_coleta"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    df_antigo = pd.read_csv("dados.csv", sep=";")
    df_final = pd.concat([df_antigo, df_novo], ignore_index=True)
except:
    df_final = df_novo

df_final.to_csv(
    "dados.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig"
)
