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

df = pd.DataFrame(dados["data"])

df["data_coleta"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

df.to_csv(
    "dados.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print("CSV atualizado")
