# -*- coding: utf-8 -*-
"""Copia a edição atual (raiz) para edicoes/NN/, ajustando os caminhos.

Uso:  python ferramentas/arquivar_edicao.py 02

- imagens/ passam a ser ../../imagens/
- endereços canônicos passam a apontar para /zinejuk/edicoes/NN/
- o link "Edição anterior" do topo vira "← Ir para a edição atual"
Os redirecionamentos (raiz -> edicoes/NN) são criados depois, ao gerar a edição nova.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://jukcattani.com.br/zinejuk/"


def paginas():
    for f in sorted(RAIZ.glob("*.html")):
        txt = f.read_text(encoding="utf-8")
        if "location.replace" in txt:  # redirecionamento de edição antiga: não é desta edição
            continue
        yield f, txt


def main():
    nn = sys.argv[1] if len(sys.argv) > 1 else "02"
    destino = RAIZ / "edicoes" / nn
    destino.mkdir(parents=True, exist_ok=True)
    for f, txt in paginas():
        txt = txt.replace('src="imagens/', 'src="../../imagens/')
        txt = txt.replace("url('imagens/", "url('../../imagens/")
        txt = re.sub(r'(href|content)="' + re.escape(BASE) + r'([a-z0-9-]+\.html)"',
                     lambda m: f'{m.group(1)}="{BASE}edicoes/{nn}/{m.group(2)}"', txt)
        txt = re.sub(r'<a href="edicoes/\d+/index\.html" style="color:inherit">Edição anterior: #\d+</a>',
                     '<a href="../../index.html" style="color:inherit">← Ir para a edição atual</a>', txt)
        (destino / f.name).write_text(txt, encoding="utf-8")
        print(f"ok  edicoes/{nn}/{f.name}")


if __name__ == "__main__":
    main()
