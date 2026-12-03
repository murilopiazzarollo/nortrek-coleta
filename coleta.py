import os
import requests
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = "ntrk_91478ed81bf6ae0cdc4a59eb40c82971bd35a1b267157e59"

URL = "https://nortrek.carsten.com.br/api/RelPlacas.php"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

resp = requests.get(URL, headers=headers)

resp.raise_for_status()

dados = resp.json()

# Extrai apenas a lista de registros
df_novo = pd.DataFrame(dados["data"])

# Horário de Brasília
agora = datetime.now(ZoneInfo("America/Sao_Paulo"))

df_novo["data_coleta"] = agora.strftime("%Y-%m-%d")
df_novo["hora_coleta"] = agora.strftime("%H:%M:%S")

ARQUIVO = "dados.csv"

# Mantém histórico
if os.path.exists(ARQUIVO):

    df_antigo = pd.read_csv(
        ARQUIVO,
        sep=";",
        dtype=str,
        low_memory=False
    )

    df_final = pd.concat(
        [df_antigo, df_novo],
        ignore_index=True
    )

else:
    df_final = df_novo

# Salva novamente
df_final.to_csv(
    ARQUIVO,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

print(
    f"Coleta realizada com sucesso em "
    f"{agora.strftime('%d/%m/%Y %H:%M:%S')}"
)

print(
    f"Registros adicionados: {len(df_novo)}"
)

print(
    f"Total de registros no histórico: {len(df_final)}"
)
