from pathlib import Path
from tkinter import filedialog
import pandas as pd

from parser import separar_nome

def selecionar_pasta():
    pasta_selecionada = filedialog.askdirectory()

    if not pasta_selecionada:
        return None

    dados_ok = []
    dados_nok = []
    for arquivo in Path(pasta_selecionada).rglob("*"):
        if not arquivo.is_file():
            continue
        
        nome = separar_nome(arquivo.name)
        if nome["valido"] != True:
            arquivos_nok = {
                "nome": arquivo.name,
                "pasta": arquivo.parent.name,
                "caminho": str(arquivo),
                "tamanho": arquivo.stat().st_size
            }
            dados_nok.append(arquivos_nok)

        else:
            arquivos_ok = {
                "prefixo": nome["prefixo"],
                "sequencial": nome["sequencial"],
                "nome": arquivo.name,
                "pasta": arquivo.parent.name,
                "caminho": str(arquivo),
                "tamanho": arquivo.stat().st_size
            }
            dados_ok.append(arquivos_ok)


    df = pd.DataFrame(dados_ok + dados_nok)

    return df, len(dados_ok), len(dados_nok)
