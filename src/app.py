import csv, json, re, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
MODELO = "llama3.2"

def carregar():
    with open(RAIZ.parent / "data" / "topicos.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def extrair_minutos(texto):
    t = texto.lower().replace(",", ".")
    h = re.search(r"(\d+(?:\.\d+)?)\s*(?:h(?![a-z])|hora)", t)
    m = re.search(r"(\d+)\s*min", t) or re.search(r"\dh\s*(\d+)", t)
    total = (float(h[1]) * 60 if h else 0) + (int(m[1]) if m else 0)
    return int(total) or None

def montar_plano(topicos, minutos, feitos):
    vistos, plano = set(feitos), []
    for t in topicos:
        if t["id"] in vistos or (t["prerequisito"] and t["prerequisito"] not in vistos):
            continue
        if int(t["minutos"]) <= minutos:
            plano.append(t)
            vistos.add(t["id"])
            minutos -= int(t["minutos"])
    return plano

def formatar(lista):
    return "\n".join(f'{t["id"]}. {t["topico"]} ({t["minutos"]} min). Prática: {t["pratica"]}' for t in lista)

def perguntar_ia(sistema, pergunta):
    corpo = json.dumps({"model": MODELO, "stream": False, "messages": [
        {"role": "system", "content": sistema},
        {"role": "user", "content": pergunta}]}).encode()
    req = urllib.request.Request("http://localhost:11434/api/chat", corpo,
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["message"]["content"]

def responder(pergunta, topicos, feitos):
    minutos = extrair_minutos(pergunta)
    plano = montar_plano(topicos, minutos, feitos) if minutos else []
    texto_plano = formatar(plano) or ("Nenhum tópico cabe nesse tempo." if minutos else "Tempo não informado.")
    if minutos:
        return "Seu plano:\n" + texto_plano
    base = "\n".join(str(t) for t in topicos)
    sistema = f'{(RAIZ / "prompt.txt").read_text(encoding="utf-8")}\nBASE:\n{base}\nCONCLUÍDOS: {sorted(feitos)}\nPLANO:\n{texto_plano}'
    try:
        resposta = perguntar_ia(sistema, pergunta)
        frase = "Não tenho essa informação na minha base."
        return frase if frase in resposta else resposta
    except OSError:
        return "(IA indisponível, resposta direta da base)\n" + (texto_plano if minutos else formatar(topicos))

def main():
    topicos, feitos = carregar(), set()
    print("Guia de Estudos. Diga quanto tempo você tem. '/feito 1' marca um tópico; 'sair' encerra.")
    while (p := input("\nVocê: ").strip()).lower() != "sair":
        if p.startswith("/feito"):
            feitos.update(p.split()[1:])
            print("Concluídos:", ", ".join(sorted(feitos)) or "nenhum")
        elif p:
            print("Guia:", responder(p, topicos, feitos))

if __name__ == "__main__":
    main()
