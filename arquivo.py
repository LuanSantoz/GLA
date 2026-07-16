from pathlib import Path
from tkinter import filedialog
import pandas as pd

from parser import separar_nome

def selecionar_pasta():
    pasta_selecionada = filedialog.askdirectory()

    dados = []
    for arquivo in Path(pasta_selecionada).rglob("*"):
        if not arquivo.is_file():
            continue
        
        nome = separar_nome(arquivo.name)
        if nome["valido"] != True:
            continue

        temp = {
            "prefixo": nome["prefixo"],
            "sequencial": nome["sequencial"],
            "extensao": arquivo.suffix,
            "pasta": arquivo.parent.name,
            "caminho": str(arquivo),
            "tamanho": arquivo.stat().st_size
        }
        dados.append(temp)

    df = pd.DataFrame(dados)

    return df
