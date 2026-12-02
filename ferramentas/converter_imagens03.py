# -*- coding: utf-8 -*-
"""Converte as fotos originais da Edição #03 para .webp (site) e .jpg 1200x630 (compartilhamento).

1. Coloque as fotos em  imagens/originais/edicao-03/  (nomes do rascunho, veja ORIGEM).
   Fotos da Confra vão em  imagens/originais/edicao-03/confra/  (qualquer nome; viram confra-01, 02...).
2. Rode:  python ferramentas/converter_imagens03.py
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / "imagens" / "originais" / "edicao-03"

# nome da foto original (sem extensão, minúsculas) -> (destino em imagens/, og ou None, tipo)
ORIGEM = {
    "dra ana abertura - editado": ("ana-record-russomanno.webp", "ana-record-russomanno.jpg", "foto"),
    "infografico caso russomano": ("infografico-caso-russomanno.webp", None, "grafico"),
    "edu": ("hoftv-eduardo.webp", "hoftv-midia-propria.jpg", "foto"),
    "img_8716": ("sucesso-do-cliente.webp", "sucesso-do-cliente.jpg", "foto"),
    "reuniao relacionamento": ("sucesso-do-cliente-reuniao.webp", None, "foto"),
    "ranking novembro": ("ranking-elogios-novembro.webp", "elogios-de-novembro.jpg", "escuro"),
    "joao": ("joao-junior.webp", "joao-1-ano.jpg", "foto"),
    "guilherme cecilia": ("guilherme-cecilia.webp", None, "foto"),
    "imagem (9)": ("resguardia-1.webp", "resguardia-experience.jpg", "foto"),
    "imagem (2)": ("resguardia-2.webp", None, "foto"),
    "advm": ("advm-fim-do-caos.webp", "advm-fim-do-caos.jpg", "foto"),
    "advm guilherme": ("advm-guilherme.webp", None, "foto"),
    "novembro azul": ("novembro-azul.webp", "novembro-azul.jpg", "foto"),
    "claude para dras": ("claude-para-dras.webp", "claude-para-dras.jpg", "foto"),
    "esdras": ("pessoas/esdras-morais.webp", None, "rosto"),
    "simone": ("pessoas/simone-stefanello.webp", None, "rosto"),
    "juliana": ("pessoas/juliana-meireles.webp", None, "rosto"),
    "karolayne": ("pessoas/karolayne-fuster.webp", None, "rosto"),
    # aniversariantes de novembro
    "gabriel": ("pessoas/gabriel-bellini.webp", None, "rosto"),
    "dani": ("pessoas/dani-sisnandes.webp", None, "rosto"),
    "luiz": ("pessoas/luiz-fernando.webp", None, "rosto"),
}

# recortes manuais (fotos de corpo inteiro): chave -> filtro ffmpeg aplicado antes de redimensionar
RECORTE = {}


def ff(*args):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *map(str, args)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip() or "ffmpeg falhou")


def webp(src, dst, tipo, pre=""):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if tipo == "rosto":
        vf = pre + "scale=400:400:force_original_aspect_ratio=increase,crop=400:400:(iw-400)/2:(ih-400)*0.3"
    else:
        vf = pre + "scale='min(1600,iw)':-2"
    ff("-i", src, "-vf", vf, "-frames:v", "1", "-c:v", "libwebp", "-quality", "82", dst)


def og(src, dst, tipo):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if tipo in ("grafico", "escuro"):
        cor = "0x1d2639" if tipo == "escuro" else "0xfdf9f0"
        vf = (f"scale=1200:630:force_original_aspect_ratio=decrease,"
              f"pad=1200:630:(ow-iw)/2:(oh-ih)/2:color={cor}")
    else:
        vf = "scale=1200:630:force_original_aspect_ratio=increase,crop=1200:630:(iw-1200)/2:(ih-630)*0.45"
    ff("-i", src, "-vf", vf, "-frames:v", "1", "-q:v", "3", dst)


def main():
    ORIG.mkdir(parents=True, exist_ok=True)
    arquivos = {f.stem.lower().strip(): f for f in ORIG.iterdir() if f.is_file()}
    faltando = []
    for chave, (destino, o, tipo) in ORIGEM.items():
        src = arquivos.get(chave)
        if not src:
            faltando.append(chave)
            continue
        try:
            webp(src, RAIZ / "imagens" / destino, tipo, RECORTE[chave] + "," if chave in RECORTE else "")
            print(f"ok  imagens/{destino}  <-  {src.name}")
            if o:
                og(src, RAIZ / "og" / o, tipo)
                print(f"ok  og/{o}")
        except RuntimeError as e:
            print(f"ERRO {src.name}: {e}")

    confra = sorted(f for f in (ORIG / "confra").glob("*") if f.is_file()) if (ORIG / "confra").exists() else []
    for i, src in enumerate(confra, 1):
        webp(src, RAIZ / "imagens" / f"confra-{i:02d}.webp", "foto")
        if i == 1:
            og(src, RAIZ / "og" / "confra-2026.jpg", "foto")
    if confra:
        print(f"ok  {len(confra)} fotos da Confra")
    else:
        faltando.append("fotos da Confra (pasta confra/)")

    if faltando:
        print("\nAinda faltam:", ", ".join(faltando))


if __name__ == "__main__":
    main()
