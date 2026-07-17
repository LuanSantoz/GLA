import re
from pathlib import Path

def separar_nome(name):

    nome_tratado = Path(name).stem
    partes = re.match(
        r"([A-Za-z]+)\s+(\d+)",
        nome_tratado
    )
    
    if partes is None:
        return {
            "valido": False,
            "erro": "nome fora do padrão"
        }
    return {
        "valido": True,
        "prefixo": partes.group(1),
        "sequencial": partes.group(2)
    }
