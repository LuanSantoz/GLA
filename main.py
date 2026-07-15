import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import pandas as pd
import os

#criando a janela principal
janela = tk.Tk()
janela.title("Gerador de lista de arquivos")

janela.geometry("400x300")

# função para selecionar a pasta e gerar a lista de arquivos
pasta_selecionada = ""

def selecionar_pasta():
    global pasta_selecionada
    pasta_selecionada = filedialog.askdirectory()

    label.config(text=f'Status: Pasta selecionada com sucesso.\n\n {pasta_selecionada}')

    dados = []
    for arquivo in Path(pasta_selecionada).rglob('*'):

        if arquivo.is_file():

            temp = {
                "nome": arquivo.name,
                "extensao": arquivo.suffix,
                "pasta": arquivo.parent.name,
                "caminho": str(arquivo),
                "tamanho": arquivo.stat().st_size
            }
            dados.append(temp)

    df = pd.DataFrame(dados)

    pasta_programa = Path(__file__).parent

    arquivo_excel = pasta_programa / "lista_de_arquivos.xlsx"

    df.to_excel(arquivo_excel, index=False)

    label.config(
        text=f"""Status:\n
        {len(dados)} arquivos encontrados\n\n
        planilha gerada com sucesso em:\n
        {arquivo_excel}"""
    )


# botão para selecionar a pasta e label para exibir o status da seleção
botao = tk.Button(
    janela,
    text="selecionar pasta",
    command=selecionar_pasta
)
botao.pack(pady=20)


label = tk.Label(
    janela,
    text=f"Status: Aguardando seleção...",
    wraplength=350
)
label.pack(pady=20)

# iniciando a janela principal
janela.mainloop()