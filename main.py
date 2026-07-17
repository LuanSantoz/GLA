import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import pandas as pd

from arquivo import selecionar_pasta

#criando a janela principal
janela = tk.Tk()
janela.title("Gerador de lista de arquivos")

janela.geometry("400x300")

# função para selecionar a pasta e gerar a lista de arquivos
pasta_selecionada = ""

def criar_planilha():
    label.config(text=f'Status: Pasta selecionada com sucesso.\n\n {pasta_selecionada}')

    df, arquivos_ok, arquivos_nok = selecionar_pasta()

    pasta_programa = Path(__file__).parent

    arquivo_excel = pasta_programa / "lista_de_arquivos.xlsx"

    df.to_excel(arquivo_excel, index=False)

    if arquivos_nok :
        pass

    label.config(
        text=f"""Status:\n
        {len(df)} arquivos encontrados\n
        {arquivos_ok} arquivos salvos corretamente \n
        {arquivos_nok} arquivos salvos incorrentamente! Tá vacilando cara!\n



        planilha gerada com sucesso em:\n
        {arquivo_excel}"""
    )

#def atualizar_db():
#    with open("Z:\ENGENHARIA\FUNCIONÁRIOS\Luan Rocha\scripts\SOS\js\db.js", "w", encoding="UTF-8") as arquivo:
#       print(arquivo)


# botão para selecionar a pasta e label para exibir o status da seleção
botao = tk.Button(
    janela,
    text="selecionar pasta",
    command=criar_planilha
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