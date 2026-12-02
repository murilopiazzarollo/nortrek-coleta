import requests
import pandas as pd
from datetime import datetime

TOKEN = "ntrk_91478ed81bf6ae0cdc4a59eb40c82971bd35a1b267157e59"

url = "https://nortrek.carsten.com.br/api/RelPlacas.php"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

resp = requests.get(url, headers=headers)

dados = resp.json()

df_novo = pd.json_normalize(dados)

df_novo["data_coleta"] = datetime.now().strftime("%Y-%m-%d")

try:
    df_antigo = pd.read_csv("dados.csv")

    df_final = pd.concat(
        [df_antigo, df_novo],
        ignore_index=True
    )

except:
    df_final = df_novo

df_final.to_csv(
    "dados.csv",
    index=False,
    sep=";"
)

print("Arquivo atualizado com sucesso")
