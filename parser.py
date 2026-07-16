from pathlib import Path

def separar_nome(name):

    nome_tratado = Path(name).stem
    partes = nome_tratado.replace("-", " ").split(" ")
    
    if len(partes) < 2:
        return {
            "valido": False,
            "erro": "nome fora do padrão"
        }
    return {
        "valido": True,
        "prefixo": partes[0],
        "sequencial": partes[1]
    }
