#!/usr/bin/env python3
"""Extrai palavras-chave e divide a transcrição em blocos temáticos de N minutos."""
import sys, re
from collections import Counter

txt = sys.argv[1] if len(sys.argv) > 1 else "output/transcricao.txt"
bloco_min = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0

STOP = set("""a o e é de da do das dos em no na nos nas um uma que não sim se por para pra com como mas mais já foi ser tem têm ter está tá são ao aos à às eu você ele ela nós eles elas me te lhe meu minha seu sua isso isto aqui ali lá então né enfim tal assim muito pouco bem mal quando onde qual quem porque porquê tudo nada cada vai vou fui era ficou fica ficar estava estou vez vezes gente coisa coisas também até só ainda depois antes agora hoje ontem aí dele dela deles delas esse essa esses essas este esta aquele aquela num numa uns umas seja sido sendo há dois duas três outro outra outros outras mesmo mesma la o(a)""".split())

linhas = []
for l in open(txt, encoding="utf-8"):
    m = re.match(r"\[\s*([\d.]+)s\]\s*(.*)", l)
    if m:
        linhas.append((float(m.group(1)), m.group(2)))

if not linhas:
    sys.exit("Nenhuma linha com timestamp encontrada.")

def palavras(texto):
    return [w for w in re.findall(r"[a-záéíóúâêôãõçü]{4,}", texto.lower()) if w not in STOP]

print("=== PALAVRAS-CHAVE GERAIS ===")
geral = Counter(palavras(" ".join(t for _, t in linhas)))
for w, n in geral.most_common(30):
    print(f"  {w}: {n}")

print(f"\n=== BLOCOS DE {bloco_min:.0f} MIN ===")
passo = bloco_min * 60
fim = linhas[-1][0]
t0 = 0
while t0 <= fim:
    trecho = " ".join(t for s, t in linhas if t0 <= s < t0 + passo)
    top = [w for w, _ in Counter(palavras(trecho)).most_common(8)]
    print(f"[{t0/60:5.1f}–{(t0+passo)/60:5.1f} min] {', '.join(top)}")
    t0 += passo
