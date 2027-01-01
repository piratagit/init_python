import json
from pathlib import Path

with Path("json_files/dados.json").open() as arquivo:
    dados = json.load(arquivo)
print(dados["nome"])
print(dados["valores"])

