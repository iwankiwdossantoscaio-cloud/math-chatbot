import re
from fractions import Fraction

AJUDA = "Por enquanto só resolvo equações como 2x + 5 = 15."


def responder(texto):
    texto = texto.lower().replace("−", "-")
    # pega o trecho matemático que contém o "="
    trecho = re.search(r"[\d x=+\-*/^().,²]*=[\d x=+\-*/^().,²]*", texto)
    if not trecho:
        return AJUDA
    eq = trecho.group().replace(" ", "").rstrip(".,")
    # fullmatch: se sobrar qualquer coisa (x², 2 x's), recusa em vez de errar
    m = re.fullmatch(r"(-?\d*)x([+-]\d+)?=(-?\d+)", eq)
    if not m:
        return AJUDA

    a = int(m[1] + "1") if m[1] in ("", "-") else int(m[1])
    b = int(m[2] or 0)
    c = int(m[3])
    if a == 0:
        return "O coeficiente de x não pode ser zero."

    passos = []
    if b:
        op = "Subtraia" if b > 0 else "Some"
        passos.append(f"{op} {abs(b)} dos dois lados: {a}x = {c - b}")
    if a != 1:
        passos.append(f"Divida os dois lados por {a}")
    passos.append(f"Resultado: x = {Fraction(c - b, a)}")
    return "\n".join(f"Passo {i}: {p}" for i, p in enumerate(passos, 1))
