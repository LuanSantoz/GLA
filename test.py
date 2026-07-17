import re

resultado = re.match(
    r"([A-Za-z]+)\s(\d+)",
    "document.txt"
)

print(resultado)