# -*- coding: utf-8 -*-
"""Converte as fotos originais da Edição #02 para .webp (site) e .jpg 1200x630 (compartilhamento).

1. Coloque as fotos originais em  imagens/originais/edicao-02/
   (os nomes podem ser os do rascunho; veja a lista ORIGEM abaixo).
2. Rode:  python ferramentas/converter_imagens02.py

Precisa do ffmpeg (já instalado em C:/ffmpeg/bin).
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / "imagens" / "originais" / "edicao-02"

# nome da foto original (sem extensão, sem diferenciar maiúsculas)  ->  (destino em imagens/, og/ ou None, tipo)
ORIGEM = {
    "podio jukween": ("jukween-podio.webp", None, "foto"),
    "treinamento guilherme": ("treinamento-guilherme.webp", "por-que-alguem-escolheria-voce.jpg", "foto"),
    "ranking individual de menções (a4 (horizontal))": ("ranking-elogios-outubro.webp", "elogios-de-outubro.jpg", "escuro"),
    "jana": ("assessoria-ativa.webp", "assessoria-ativa.jpg", "foto"),
    "contrato": ("denuncia-arquivada.webp", "denuncia-arquivada.jpg", "foto"),
    "juk after": ("juk-after.webp", "juk-after.jpg", "foto"),
    "tati cotrim": ("tati-cotrim.webp", "treinamento-claude.jpg", "foto"),
    "img_4709": ("outubro-rosa.webp", "outubro-rosa.jpg", "foto"),
    "mockup": ("boas-vindas.webp", "boas-vindas.jpg", "foto"),
    "brunna leticia": ("caixa-volta-a-respirar.webp", "caixa-volta-a-respirar.jpg", "foto"),
    # rostos (matéria da Assessoria Ativa) e aniversariantes
    "ana": ("pessoas/ana-bittencourt.webp", None, "rosto"),
    "monique": ("pessoas/monique-bitencourt.webp", None, "rosto"),
    "brunna": ("pessoas/brunna-viana.webp", None, "rosto"),
    "maite": ("pessoas/maite-guerra.webp", None, "rosto"),
    "gabriela": ("pessoas/gabriela-saling.webp", None, "rosto"),
    "anyelle": ("pessoas/anyelle-mendes.webp", None, "rosto"),
    "thayse": ("pessoas/thayse-mattei.webp", None, "rosto"),
    "theivison": ("pessoas/theivison-rocha.webp", None, "rosto"),
    "eduardo": ("pessoas/eduardo-matzenbacher.webp", None, "rosto"),
}

# recortes manuais (para fotos de corpo inteiro): chave -> filtro ffmpeg aplicado antes de redimensionar
RECORTE = {
    "ana": "crop=1800:1800:790:1300",
    "theivison": "crop=560:560:260:0",
    "thayse": "crop=560:560:250:30",
}

# matérias que não têm foto própria usam esta imagem de compartilhamento
OG_GENERICA = "edicao-02.jpg"
OG_FUNDO = "0x2a3550"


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
        vf = "scale='min(1600,iw)':-2"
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


def og_generica():
    dst = RAIZ / "og" / OG_GENERICA
    logo = RAIZ / "imagens" / "logo-zine-juk.png"
    ff("-f", "lavfi", "-i", f"color=c={OG_FUNDO}:s=1200x630", "-i", logo, "-filter_complex",
       "[1]scale=640:-1[l];[0][l]overlay=(W-w)/2:(H-h)/2", "-frames:v", "1", "-q:v", "3", dst)
    print("ok  og/" + OG_GENERICA)


def main():
    if not ORIG.exists():
        ORIG.mkdir(parents=True)
        print(f"Pasta criada: {ORIG}\nColoque as fotos lá e rode de novo.")
    arquivos = {f.stem.lower().strip(): f for f in ORIG.iterdir() if f.is_file()}
    faltando = []
    for chave, (destino, ogs, tipo) in ORIGEM.items():
        src = arquivos.get(chave)
        if not src:
            faltando.append(chave)
            continue
        try:
            webp(src, RAIZ / "imagens" / destino, tipo, RECORTE[chave] + "," if chave in RECORTE else "")
            print(f"ok  imagens/{destino}  <-  {src.name}")
            for o in ([ogs] if isinstance(ogs, str) else ogs or []):
                og(src, RAIZ / "og" / o, tipo)
                print(f"ok  og/{o}")
        except RuntimeError as e:
            print(f"ERRO {src.name}: {e}")
    og_generica()
    if faltando:
        print("\nAinda faltam as fotos:", ", ".join(faltando))


if __name__ == "__main__":
    main()
