# -*- coding: utf-8 -*-
"""Gera as páginas da Edição #03 do ZINE JUK na raiz do projeto.

Os estilos base são lidos de edicoes/01/ (mesmo visual das outras edições).
Notícias das edições anteriores que estavam na raiz viram redirecionamento
para edicoes/01/ ou edicoes/02/.

Uso:  python ferramentas/gerar_edicao03.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ED01 = RAIZ / "edicoes" / "01"
ED02 = RAIZ / "edicoes" / "02"
BASE_URL = "https://jukcattani.com.br/zinejuk/"

ED = "Edição #03"
MES = "Novembro"
ANO = "2026"
STRIP_ED = f"{ED} — {MES} / {ANO}"
FOOTER_ED = f"ZINE JUK · {ED} · {MES} de {ANO}"
PROX_ED = "Edição #04"
PAUTAS = "https://jukcattani.com.br/pautas/"
OG_PADRAO = "edicao-03.jpg"


def css_de(nome):
    txt = (ED01 / nome).read_text(encoding="utf-8")
    return re.search(r"<style>(.*?)</style>", txt, re.S).group(1)


CSS_EDICAO = css_de("edicao.html")
CSS_MATERIA = css_de("materia.html")
CSS_CAPA = css_de("index.html")

CSS_EXTRA_EDICAO = """
    .linha-fina {
      font-family: 'Fraunces', serif;
      font-style: italic;
      font-size: 18px;
      line-height: 1.5;
      color: var(--muted);
      margin: -6px 0 22px;
    }

    .credito {
      font-size: 12px;
      color: var(--muted);
      margin: -4px 0 18px;
    }

    .dupla {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      margin: 0 0 22px;
    }

    .dupla .photo {
      margin: 0;
    }

    @media (max-width: 640px) {
      .dupla {
        grid-template-columns: 1fr;
      }
    }

    .galeria {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(170px, 1fr));
      gap: 8px;
      margin: 6px 0 26px;
    }

    .galeria a {
      display: block;
      overflow: hidden;
      border-radius: 4px;
      background: var(--navy);
    }

    .galeria img {
      display: block;
      width: 100%;
      aspect-ratio: 3 / 4;
      object-fit: cover;
      object-position: center 30%;
      transition: transform .3s;
    }

    .galeria a:hover img {
      transform: scale(1.04);
    }

    .artigo .aniversariantes {
      grid-template-columns: repeat(2, 1fr);
      margin: 6px 0 22px;
    }

    .artigo .aniversariantes .av {
      width: 64px;
      height: 64px;
      font-size: 16px;
      border: 2px solid var(--gold-soft);
    }

    @media (max-width: 900px) {
      .artigo .aniversariantes {
        grid-template-columns: 1fr;
      }
    }

    .pessoa .fala {
      font-style: italic;
      color: var(--navy-deep);
      margin-top: 8px;
    }

    .link-box {
      display: block;
      text-decoration: none;
      color: inherit;
    }

    .link-box b {
      display: block;
      font-family: 'Fraunces', serif;
      font-size: 17px;
      line-height: 1.3;
      color: var(--navy-deep);
      margin-bottom: 6px;
    }

    .link-box span {
      font-size: 12.5px;
      color: var(--muted);
    }

    .link-box em {
      display: inline-block;
      margin-top: 10px;
      font-style: normal;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: .1em;
      text-transform: uppercase;
      color: var(--navy-deep);
      border-bottom: 2px solid var(--gold);
    }
"""

CSS_EXTRA_CAPA = """
    .note h4 a {
      color: inherit;
      text-decoration: none;
    }

    .note h4 a:hover {
      color: var(--gold);
    }

    a.thumb {
      display: block;
    }

    .mural-texto {
      margin: 16px 0 0;
      font-size: 12.5px;
      line-height: 1.6;
      color: #4b5164;
    }

    .mural-texto b {
      color: var(--navy-deep);
    }

    .mural-texto a {
      color: var(--navy-deep);
    }
"""

CSS_EXTRA_MATERIA = """
    .links-hoftv {
      list-style: none;
      margin: 0;
      padding: 0;
      font-size: 13px;
      line-height: 1.9;
    }

    .links-hoftv a {
      color: var(--navy-deep);
      font-weight: 600;
    }
"""

SHARE_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/>'
             '<circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.6" y1="10.6" x2="15.4" '
             'y2="6.4"/><line x1="8.6" y1="13.4" x2="15.4" y2="17.6"/></svg>')

SCRIPT_SHARE = """
  <script>
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('.share') : null;
      if (!b) return;
      var url = b.getAttribute('data-url');
      var titulo = b.getAttribute('data-titulo') || document.title;
      if (navigator.share) {
        navigator.share({ title: titulo, url: url }).catch(function () { });
        return;
      }
      var ok = function () {
        b.classList.add('ok');
        setTimeout(function () { b.classList.remove('ok'); }, 1600);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(url).then(ok, function () { window.prompt('Copie o link:', url); });
      } else {
        window.prompt('Copie o link:', url);
      }
    });
  </script>
"""

FONTS = """  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">"""

# ---------------------------------------------------------------- editorias
EDITORIAS = {
    "movimento": ("Movimento Juk", "O que o nosso trabalho provoca lá fora."),
    "prova-de-bastidor": ("Prova de Bastidor", "Conquista de bastidor, com prova e técnica."),
    "a-juk-ouviu": ("A Juk Ouviu", "O que o time trouxe, e o que já mudou por causa disso."),
    "collab": ("Collab do Mês", "Quando áreas diferentes se juntam para construir algo novo."),
    "voz-do-time": ("Voz do Time", "Gente da Juk falando com a Juk."),
    "elogios": ("Elogios do Mês", "Quem os clientes fizeram questão de lembrar pelo nome."),
    "confra": ("Confra Juk 2026", "Galeria de fotos da confraternização."),
    "cattaverso": ("Cattaverso", "Notícias do ecossistema Cattani."),
    "aniversariantes": ("Feliz aniversário pra quem faz a Juk ser a Juk", f"Aniversariantes de {MES.lower()}."),
}

# aniversariantes de novembro: (iniciais, foto em imagens/pessoas/, nome, data, área, texto)
ANIVERSARIANTES = [
    ("GB", "gabriel-bellini.webp", "Gabriel Bellini", "14/11", "Comercial",
     "Fecha venda no comercial, pega onda nas horas vagas e conversa com a IA como quem troca ideia com um colega "
     "de time. Em casa, é cercado de boa companhia: Simba, Nala e a Giovana."),
    ("DS", "dani-sisnandes.webp", "Dani Sisnandes", "27/11", "Marketing",
     "Nossa coordenadora de marketing, que também é jornalista e DJ. Com um café na mão e a vontade de tocar "
     "sempre por perto, resolve as divergências do dia a dia com muito bom humor. Mãe de planta e de pet, cuida "
     "de tudo com carinho, inclusive do time."),
    ("LF", "luiz-fernando.webp", "Luiz Fernando", "29/11", "Administrativo",
     "Treina e luta jiu-jitsu, e tem no café o combustível pra qualquer rodada. Entre prazos e uma rotina maluca, "
     "leva pro escritório o que aprendeu no tatame: calma na hora de pensar, firmeza na hora de agir e disciplina "
     "pra chegar lá."),
]

NAV = [
    ("Capa", "index.html", "index.html"),
    ("Voz do Time", "materia.html", "materia.html"),
    ("Movimento Juk", "#movimento", "edicao.html#movimento"),
    ("Prova de Bastidor", "#prova-de-bastidor", "edicao.html#prova-de-bastidor"),
    ("A Juk Ouviu", "#a-juk-ouviu", "edicao.html#a-juk-ouviu"),
    ("Collab do Mês", "#collab", "edicao.html#collab"),
    ("Elogios do Mês", "#elogios", "edicao.html#elogios"),
    ("Confra", "#confra", "edicao.html#confra"),
    ("Cattaverso", "#cattaverso", "edicao.html#cattaverso"),
] + ([("Aniversariantes", "#aniversariantes", "edicao.html#aniversariantes")] if ANIVERSARIANTES else [])


def nav(pagina):
    """pagina: 'capa' | 'edicao' | 'materia' | 'noticia'"""
    linhas = []
    for nome, local, externo in NAV:
        if pagina == "capa" and nome == "Capa":
            linhas.append('      <a href="#" class="on">Capa</a>')
        elif pagina == "materia" and nome == "Voz do Time":
            linhas.append('      <a href="#" class="on">Voz do Time</a>')
        elif pagina == "edicao":
            linhas.append(f'      <a href="{local}">{nome}</a>')
        else:
            linhas.append(f'      <a href="{externo}">{nome}</a>')
    return "    <nav>\n" + "\n".join(linhas) + "\n    </nav>"


def strip(primeiro="Circulação interna · Juk Cattani"):
    return f"""    <div class="strip">
      <span>{primeiro}</span>
      <span class="gold">{STRIP_ED}</span>
      <span><a href="edicoes/02/index.html" style="color:inherit">Edição anterior: #02</a></span>
    </div>"""


def rodape():
    return f"""    <footer>
      <span>{FOOTER_ED}</span>
      <span>Jornal interno da Juk Cattani</span>
    </footer>"""


def cta(botao_href="edicao.html", botao_txt="Ler a edição completa"):
    return f"""    <section class="cta">
      <div>
        <h5>Tem pauta para a {PROX_ED}?</h5>
        <p>Conta pra gente: uma conquista de bastidor, uma boa notícia do seu núcleo ou alguém que merece um
          "aí tu veio". Envie pela <a href="{PAUTAS}" target="_blank" rel="noopener">página de pautas</a>.</p>
      </div>
      <a class="btn" href="{botao_href}">{botao_txt}</a>
    </section>

{rodape()}"""


def esc_attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def share(arquivo, titulo):
    return f"""            <div class="share-fim">
              <span>Compartilhar</span>
              <button class="share" type="button" data-url="{BASE_URL}{arquivo}" data-titulo="{esc_attr(titulo)}" title="Compartilhar esta matéria" aria-label="Compartilhar esta matéria">{SHARE_SVG}</button>
            </div>"""


def foto(src, alt, legenda="", classe="photo card", ar="16 / 9", extra=""):
    cap = f"\n              <figcaption>{legenda}</figcaption>" if legenda else ""
    return f"""            <figure class="{classe}" style="--ar: {ar}{extra}">
              <img src="imagens/{src}" alt="{esc_attr(alt)}" onerror="this.parentNode.style.display='none'">{cap}
            </figure>"""


def pull(texto, quem=""):
    q = f"\n              <span>{quem}</span>" if quem else ""
    return f"""            <div class="pull">
              <p>“{texto}”</p>{q}
            </div>"""


def og_meta(titulo, descricao, arquivo, og_img):
    if not (RAIZ / "og" / og_img).exists():
        og_img = OG_PADRAO
    return f"""  <meta name="description" content="{esc_attr(descricao)}">
  <link rel="canonical" href="{BASE_URL}{arquivo}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="ZINE JUK · Juk Cattani">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:title" content="{esc_attr(titulo)}">
  <meta property="og:description" content="{esc_attr(descricao)}">
  <meta property="og:url" content="{BASE_URL}{arquivo}">
  <meta property="og:image" content="{BASE_URL}og/{og_img}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc_attr(titulo)}">
  <meta name="twitter:card" content="summary_large_image">"""


def galeria_confra():
    fotos = sorted((RAIZ / "imagens").glob("confra-*.webp"))[1:]  # a 01 (foto do grupo) abre a matéria
    if not fotos:
        return ""
    itens = "\n".join(
        f'              <a href="imagens/{f.name}" target="_blank" rel="noopener"><img src="imagens/{f.name}" '
        f'alt="Foto da Confra Juk 2026" loading="lazy"></a>' for f in fotos)
    return f"""            <div class="galeria">
{itens}
            </div>"""


# ---------------------------------------------------------------- matérias
M = {}

M["ana"] = dict(
    arquivo="noticia-ana-record-russomanno.html", editoria="movimento", og="ana-record-russomanno.jpg",
    titulo="Juk Cattani vence Record e Russomanno no TJSP e garante a retirada de reportagem do ar",
    descricao="A nossa pitbull Ana Bittencourt consegue indenização a uma cliente da Juk exposta pela Patrulha do Consumidor.",
    corpo=f"""            <p class="linha-fina">A nossa pitbull Ana Bittencourt consegue indenização a uma cliente da Juk exposta
              pela Patrulha do Consumidor.</p>

{foto("ana-record-russomanno.webp", "Ana Bittencourt, advogada líder do núcleo Velozes e Furiosos", "Ana Bittencourt, advogada líder do núcleo Velozes e Furiosos.", ar="6000 / 3376")}

            <p>Uma das vitórias que fizeram o time vibrar no mês de novembro veio do Tribunal de Justiça de São
              Paulo. Em ação conduzida pela advogada Ana Bittencourt, líder do núcleo Velozes e Furiosos, o
              apresentador Celso Russomanno e a Record foram condenados a indenizar uma profissional cliente da Juk
              e sua clínica. Mais do que isso, a Justiça determinou a retirada da reportagem do ar.</p>

            <p>Tudo começou quando uma paciente, insatisfeita com o resultado de uma harmonização, acionou o
              programa Patrulha do Consumidor enquanto ainda conversava com a profissional pelo WhatsApp. A equipe
              foi até a clínica e gravou por cerca de 40 minutos, mesmo com a recusa da profissional.</p>

            <p>Em primeiro grau, a Justiça entendeu que prevalecia a liberdade de imprensa. Ana recorreu, e no
              segundo grau a decisão virou. A paciente também processou a profissional e perdeu nas duas
              instâncias: segundo o tribunal, as conversas entre as duas mostravam um resultado positivo, e as
              queixas só surgiram depois da exposição no programa.</p>

            <p>Ana conduziu o caso sozinha, do início ao fim. Segundo ela, o que fez a diferença foi a atenção
              máxima à cliente, a atuação 24 horas por dia antes mesmo do processo, as notificações extrajudiciais
              e uma comunicação clara, dura e assertiva. “Estratégia e coragem fizeram com que esse caso desse
              certo”, afirma.</p>

{pull("Essa decisão é um divisor e o principal não foi ganhar dano moral, foi conseguir que ela fosse removida do ar.", "Ana Bittencourt · Advogada líder do núcleo Velozes e Furiosos")}

            <p>Para Ana, a vitória vai além do escritório. Ela é um marco para toda a comunidade da harmonização,
              que, nas palavras dela, “vive sob a ameaça de pacientes levianos que ameaçam de difamação por meio de
              uma imprensa que privilegia a geração de dano e a destruição de nomes à verdade e à resolução de
              problemas”.</p>

            <a href="imagens/infografico-caso-russomanno.webp" target="_blank" rel="noopener" title="Abrir o infográfico em tamanho maior">
{foto("infografico-caso-russomanno.webp", "Linha do tempo do caso: de maio de 2024, quando a Patrulha entra na clínica, à vitória completa no TJSP em 6 de novembro de 2026", "Linha do tempo do caso. Clique para ampliar.", ar="16 / 9")}
            </a>

            <div class="callout">
              <h4>Fica o reconhecimento</h4>
              <p>À Ana, que não aceitou a primeira derrota e, com estratégia e coragem, mostrou que a reputação de
                quem trabalha sério também merece proteção. É assim que a gente luta pelos negócios mais valiosos e
                respeitados da harmonização. Parabéns, doutora!</p>
            </div>""",
)

M["novembro-azul"] = dict(
    arquivo="noticia-novembro-azul.html", editoria="movimento", og="novembro-azul.jpg",
    titulo="Novembro Azul: Quando a prevenção também se fala em pequenos gestos",
    descricao="A nossa ação de conscientização levou um recado de cuidado a cada Juker.",
    corpo=f"""            <p class="linha-fina">A nossa ação de conscientização levou um recado de cuidado a cada Juker.</p>

{foto("novembro-azul.webp", "Bilhete do Novembro Azul da Juk Cattani ao lado de um bombom, sobre um notebook", "", ar="1170 / 786")}

            <p>Neste Novembro Azul, a Juk Cattani escolheu um gesto simples para falar de um assunto que ainda
              costuma ser evitado. Cada colaborador recebeu um bilhete com um bombom, lembrando a importância da
              conscientização sobre a saúde do homem e do cuidado preventivo.</p>

            <p>A ação foi organizada pela coordenação Administrativa, Financeira e de Gestão de Pessoas e dá
              continuidade ao calendário de bem-estar iniciado com a palestra do Outubro Rosa.</p>

{pull("Foi um gesto pequeno, mas que chegou a todos e abriu espaço para uma conversa que muitas vezes ainda é evitada.", "Bruna Thamires · Coordenação Administrativa, Financeira e de Gestão de Pessoas")}

            <p>Segundo Bruna, para a Juk, cuidar da saúde das pessoas não se limita a uma data no calendário. A
              ideia é estimular o ano inteiro que cada um faça seus exames e olhe para o próprio bem-estar.</p>""",
)

M["sucesso"] = dict(
    arquivo="noticia-sucesso-do-cliente.html", editoria="prova-de-bastidor", og="sucesso-do-cliente.jpg",
    titulo="Sucesso do Cliente: Relacionamento cria fluxo para acompanhar o primeiro ano do assessorado",
    descricao="Iniciativa aproxima a Juk de quem acabou de chegar, antes que surja qualquer reclamação.",
    corpo=f"""            <p class="linha-fina">Iniciativa aproxima a Juk de quem acabou de chegar, antes que surja qualquer
              reclamação.</p>

{foto("sucesso-do-cliente.webp", "Reunião do Relacionamento", "", ar="4 / 3")}

            <p>Quem fecha uma assessoria com a Juk sempre chega cheio de expectativa. Às vezes com uma demanda
              urgente, às vezes só com a vontade de finalmente ter alguém cuidando da parte jurídica da clínica. E é
              justamente nos primeiros meses que essa relação se define: é ali que o cliente aprende a usar a
              assessoria, entende os prazos e decide, mesmo sem perceber, se fez a escolha certa.</p>

            <p>Foi olhando para esse momento que o Relacionamento criou o projeto de Sucesso do Cliente, aprovado
              pelo diretor de operações, Eduardo Matzenbacher, em 18 de novembro. O trabalho foi desenvolvido por
              Tatiana Cotrim, head da área, e pela analista Tammy Silva dos Santos.</p>

            <p>A ideia nasceu do mapa da jornada do cliente, publicado na edição passada. Cruzando o mapa com as
              pesquisas de satisfação e os feedbacks, o time chegou a uma conclusão: a Juk já sabe ouvir o cliente.
              O que faltava era se aproximar de quem acabou de chegar, antes que ele precisasse reclamar.</p>

{foto("sucesso-do-cliente-reuniao.webp", "Reunião do Relacionamento", "", ar="5712 / 3336")}

            <h4>O que acontece no primeiro ano de acompanhamento</h4>

            <p>A partir de agora, o primeiro ano do assessorado ganha marcos definidos. Logo no dia seguinte ao
              fechamento, o cliente recebe as boas-vindas com uma pergunta simples e poderosa: daqui a um ano, o
              que precisa ter acontecido para a assessoria ter valido a pena?</p>

            <p>A resposta vira o fio condutor do ano. No 30º dia, o Relacionamento confere se ele já sabe acionar a
              Juk. Aos 90 dias, observa se ele se afastou. E no nono mês, prepara um balanço de tudo o que o
              cliente viveu com o escritório, que a Stephanie Molina leva para a conversa de renovação. A regra que
              guia o fluxo é clara: nenhum cliente novo passa 60 dias sem ouvir da Juk por iniciativa da Juk.</p>

            <p>Cada cliente também passa a ter um sinal de saúde, em verde, amarelo ou vermelho, que ajuda o time a
              perceber quando algo não vai bem a tempo de agir.</p>

{pull("O objetivo final é tornar todo risco visível por cliente nos primeiros 90 dias.", "Tatiana Cotrim · Head de Relacionamento")}

            <p>Para Tatiana, tudo começa por fazer o cliente usar a assessoria desde cedo, com a expectativa certa
              de prazo e escopo, e registrar logo no início o que ele espera do ano. Assim, os ajustes acontecem no
              caminho, e não só quando o contrato está perto do fim.</p>

            <h4>Fique de olho</h4>

            <p>O fluxo está em piloto com alguns clientes que chegaram nos últimos meses e passa a valer em janeiro
              de 2027 para novos assessorados e renovações. No final de novembro, Relacionamento, Controladoria e
              Assessoria Ativa se reúnem para fechar os detalhes, e o Comercial entra na etapa de renovação.</p>

            <p>Afinal, cuidar bem de quem acabou de chegar também é uma forma de lutar pelos negócios mais valiosos
              e respeitados da harmonização.</p>

            <p class="credito">Fotos: Vanessa Bonmann</p>""",
)

M["juk-after"] = dict(
    arquivo="noticia-juk-after-fins-de-semana.html", editoria="prova-de-bastidor", og=OG_PADRAO,
    titulo="Juk After inova e testa novo modelo de plantão a partir de dezembro",
    descricao="Depois de dois meses com plantões diários, o atendimento comercial fora do expediente experimenta um modelo focado nos fins de semana.",
    corpo=f"""            <p class="linha-fina">Depois de dois meses com plantões diários, o atendimento comercial fora do
              expediente experimenta um modelo focado nos fins de semana.</p>

            <p>Quem chama a Juk pelo WhatsApp à noite ou no fim de semana, para conhecer os serviços do escritório,
              já não precisa esperar o próximo expediente. Desde sua criação, o Juk After garante que esses
              contatos sejam atendidos na hora, e o projeto segue em fase de teste, experimentando formatos para
              chegar ao modelo ideal.</p>

            <p>Em outubro e novembro, os plantões aconteceram todos os dias do mês. Em dezembro, o formato muda: o
              atendimento vai acontecer somente aos sábados e domingos. A ideia é comparar os resultados, avaliar o
              impacto na rotina dos colaboradores e na operação e, a partir disso, definir o formato mais adequado
              para a Juk.</p>

            <p>Os primeiros resultados já mostraram o potencial do projeto. Como contamos na
              <a href="edicoes/02/noticia-juk-after.html">edição passada</a>, em pouco mais de um mês de teste, o
              Juk After gerou a venda de duas assessorias e de um pacote de documentos, em conversas que começaram
              fora do expediente.</p>

{pull("Testar caminhos diferentes faz parte de qualquer projeto que nasce para dar certo.", "Bruna Thamires · Coordenadora Administrativa, Financeira e de Gestão de Pessoas")}""",
)

M["liderancas"] = dict(
    arquivo="noticia-programa-de-liderancas.html", editoria="a-juk-ouviu", og=OG_PADRAO,
    titulo="Juk Cattani investe em lideranças e começa 2027 com programa de formação",
    descricao="Seis encontros presenciais, entre janeiro e março, vão preparar os líderes do escritório com foco em pessoas, resultados e cultura.",
    corpo=f"""            <p class="linha-fina">Seis encontros presenciais, entre janeiro e março, vão preparar os líderes do
              escritório com foco em pessoas, resultados e cultura.</p>

            <p>Todo time que cresce chega a um ponto em que a forma de liderar precisa crescer junto. Foi pensando
              nisso que a Juk Cattani estruturou o Programa de Desenvolvimento de Lideranças, que começa a ser
              alinhado em dezembro e reunirá todos os líderes do escritório.</p>

            <p>A iniciativa é uma das metas da Administração para preparar os líderes com visão de longo prazo.
              Serão seis encontros presenciais, a cada quinze dias, com cerca de quatro horas de duração, entre
              janeiro e março. O trabalho vai focar nas competências comportamentais da liderança, no comportamento
              orientado a resultados e em dar ainda mais consistência à cultura da Juk no dia a dia das
              equipes.</p>

            <p>Antes dos encontros com os líderes, o programa começa pela diretoria: em dezembro, o fundador,
              Guilherme Cattani, e o diretor de operações, Eduardo Matzenbacher, fazem o alinhamento inicial com a
              consultoria.</p>

            <h4>Quem conduz</h4>

            <p>Os encontros serão conduzidos por Camila Schroeder e Marina Dias, da consultoria LCM. Camila é
              sócia-diretora da LCM e especialista em governança, gestão de riscos e estratégia, com mais de nove
              anos de experiência. Marina tem dez anos de experiência em gestão de pessoas e desenvolvimento
              organizacional, com foco em estruturas de remuneração estratégica.</p>

{pull("Quando a liderança evolui, toda a empresa evolui junto.", "Bruna Thamires · Coordenadora Administrativa, Financeira e de Gestão de Pessoas")}

            <p>Para Bruna Thamires, investir nos líderes agora é uma escolha estratégica. “Os líderes são a ponte
              entre a direção da Juk e o dia a dia das equipes, e é por meio deles que a nossa cultura ganha vida”,
              declara.</p>

            <p>Segundo ela, num momento de crescimento e de mudanças rápidas, a Juk precisa de líderes preparados
              para tomar boas decisões, desenvolver pessoas e manter o time engajado e confiante. “Desenvolver quem
              lidera é, na prática, cuidar do futuro da Juk e de cada pessoa que faz parte dela.”</p>

            <h4>Estamos de olho</h4>

            <p>O primeiro encontro com os líderes acontece em janeiro. Ao longo do programa, o Zine irá acompanhar o
              que muda na rotina das equipes.</p>""",
)

M["recesso"] = dict(
    arquivo="noticia-recesso-plantao.html", editoria="collab", og=OG_PADRAO,
    titulo="Recesso com tranquilidade: Juk Cattani mantém plantão para as urgências dos clientes",
    descricao="Entre 21 de dezembro e 3 de janeiro, boa parte do time entra em recesso, e a Juk garante atendimento ao que não pode esperar.",
    corpo="""            <p class="linha-fina">Entre 21 de dezembro e 3 de janeiro, boa parte do time entra em recesso, e a Juk
              garante atendimento ao que não pode esperar.</p>

            <p>Depois de um ano de muita luta, chegam os merecidos dias de glória dos nossos Jukers. A partir de 21
              de dezembro, a maior parte do time entra em recesso, com retorno às atividades em 4 de janeiro de
              2027.</p>

            <p>Mas urgências não tiram férias. Por isso, durante o recesso, a Juk mantém um plantão dedicado ao
              atendimento dos assessorados, para que nenhum cliente fique sem apoio num momento em que
              precisa.</p>

            <h4>Como vai funcionar</h4>

            <p>O plantão acontece em seis dias: 21, 22 e 23 de dezembro, na primeira semana, e 28, 29 e 30 de
              dezembro, na segunda. Nos dias 24 e 31 não haverá atendimento.</p>

            <h4>Fique de olho</h4>

            <p>Quem estiver de plantão receberá as orientações diretamente da coordenação. Para os demais, a Juk
              deseja um ótimo descanso: é hora de recarregar as energias e voltar com tudo em 2027.</p>""",
)

NOVOS = [
    ("EM", "esdras-morais.webp", "Esdras Pereira de Morais", "Advogado Trabalhista", "12/11",
     "Acolhido e incluído pela equipe desde o primeiro dia, Esdras tem aprendido algo novo a cada expediente. "
     "Quando o assunto é lazer, é presença garantida em eventos e festivais de música eletrônica.",
     "A cada dia, tenho aprendido algo novo e tenho certeza de que essa evolução continuará ao longo dessa jornada."),
    ("SS", "simone-stefanello.webp", "Simone Stefanello", "Analista de DP e RH", "16/11",
     "Simone já chegou com a expectativa lá em cima, e o acolhimento dos primeiros dias foi ainda melhor do que "
     "ela imaginava. Nas horas livres, adora andar de bike, cuidar dos pets e mudar os móveis de lugar: tem um "
     "lado inquieto que gosta de ver as coisas se transformando e de deixar os ambientes com a cara dela.",
     "Confesso que, mesmo chegando com muita expectativa, não imaginava que me sentiria tão acolhida logo nos "
     "primeiros dias."),
    ("JM", "juliana-meireles.webp", "Juliana Schiavon Meireles", "Assistente de Controladoria", "23/11",
     "Com a recepção da Jana e da Any, Juliana já se sente em casa, e ainda tem a companhia da Karol, que entrou "
     "no mesmo dia. Longe da mesa de trabalho, é viciada em padel e divide o coração com a Pandora, sua pug e "
     "xodó.",
     "Também fiquei feliz de ter entrado junto com a Karol: como somos novas na empresa, está sendo bem legal "
     "dividir com ela esse começo aqui."),
    ("KF", "karolayne-fuster.webp", "Karolayne Rodrigues Fuster", "Assistente Jurídica de Controladoria Pleno", "23/11",
     "Em dias de muito aprendizado, Karolayne fica cada vez mais encantada com a cultura da Juk. No tempo livre, "
     "pratica yoga, adora trilhas e agora está se aventurando em um novo esporte: a meta é aprender a surfar.",
     "Quanto mais conheço a Juk, mais impressionada fico com a cultura da empresa e com o time."),
]


def cards_novos():
    out = []
    for ini, img, nome, cargo, desde, texto, fala in NOVOS:
        out.append(f"""              <div class="pessoa">
                <div class="top">
                  <span class="av">{ini}<img src="imagens/pessoas/{img}" alt="" onerror="this.style.display='none'"></span>
                  <div><b>{nome}</b><span class="data">{cargo} · desde {desde}</span></div>
                </div>
                <p>{texto}</p>
                <p class="fala">“{fala}”</p>
              </div>""")
    return "\n".join(out)


M["novos"] = dict(
    arquivo="noticia-boas-vindas-novembro.html", editoria="voz-do-time", og=OG_PADRAO,
    titulo="Boas-vindas a quem chegou em novembro",
    descricao="Quatro novos colaboradores reforçam o Núcleo Trabalhista, a Controladoria e o RH.",
    corpo=f"""            <p class="linha-fina">Quatro novos colaboradores reforçam o Núcleo Trabalhista, a Controladoria e o
              RH.</p>

            <p>Novembro trouxe gente nova para a Juk. Quatro colaboradores chegaram ao escritório neste mês, no
              Trabalhista, na Controladoria e no RH, e já começam a deixar sua marca no time. Conheça um pouco de
              cada um:</p>

            <div class="aniversariantes">
{cards_novos()}
            </div>

            <p>Sejam muito bem-vindos! Que essa jornada seja cheia de aprendizado, conquistas e boas histórias para
              contar aqui na Juk e no Zine.</p>""",
)

M["elogios"] = dict(
    arquivo="noticia-elogios-de-novembro.html", editoria="elogios", og="elogios-de-novembro.jpg",
    titulo="Elogios de novembro",
    descricao="Ranking individual de menções dos clientes em novembro.",
    corpo=f"""{foto("ranking-elogios-novembro-v2.webp", "Ranking individual de menções de novembro", "Pódio e ranking individual de menções em novembro.", ar="2000 / 1414")}

            <div class="callout">
              <h4>O pódio de novembro</h4>
              <ul>
                <li><b>1º · Joanna</b> — 8 menções</li>
                <li><b>2º · Gabriela Saling</b> — 7 menções</li>
                <li><b>3º · Rafa</b> — 6 menções</li>
              </ul>
              <p style="margin-top:10px">E mais 4 elogios direcionados à Equipe Juk como um todo.</p>
            </div>""",
)

M["confra"] = dict(
    arquivo="noticia-confra-2026.html", editoria="confra", og="confra-2026.jpg",
    titulo="Confra Juk Cattani 2026: celebração e homenagens",
    descricao="A Confra Juk aconteceu no dia 28 de novembro e reuniu os colaboradores num dia de celebração, com entrega de troféus para quem completou anos de casa.",
    corpo=f"""{foto("confra-01.webp", "Foto do grupo na Confra Juk 2026", "Confra Juk 2026.", ar="5088 / 3532")}

            <p>Depois de um ano de muito trabalho, chegou a hora de brindar. A Confra Juk aconteceu no dia 28 de
              novembro e reuniu os colaboradores num dia de celebração, com entrega de presentes de fim de ano,
              drinks, delícias e uma roda de pagode que animou a festa até o fim.</p>

            <p>Tivemos também um discurso de agradecimento do Guilherme, lembrando as conquistas do ano e o papel
              de cada um em lutar pelos negócios mais valiosos e respeitados da harmonização.</p>

            <p>Mas um dos momentos mais emocionantes foi a entrega de troféus para quem completou anos de casa. Os
              homenageados foram:</p>

            <div class="callout">
              <h4>5 anos</h4>
              <ul>
                <li><b>Lucas Concolatto</b></li>
              </ul>
              <h4 style="margin-top:14px">3 anos</h4>
              <ul>
                <li><b>Joanna Holthausen</b></li>
                <li><b>Rafaela Martins</b></li>
                <li><b>Leandro de Freitas</b></li>
                <li><b>Leandra Rodrigues</b></li>
                <li><b>Eduardo Matzenbacher</b></li>
              </ul>
            </div>

            <p>Fica o reconhecimento a quem segue junto, ano após ano, fazendo a Juk ser única. Que venha 2027!</p>

{galeria_confra()}""",
)

M["joao"] = dict(
    arquivo="noticia-joao-1-ano.html", editoria="cattaverso", og="joao-1-ano.jpg",
    titulo="1 ano de João no time",
    descricao="João Junior completou 1 ano de casa em 10 de novembro no time Lolly, a house agency que faz o marketing do nosso ecossistema rodar.",
    corpo=f"""{foto("joao-junior.webp", "João Junior, do time Lolly", "João Junior, do time Lolly.", ar="1 / 1", extra="; max-width: 420px")}

            <p>Fica aqui o nosso registro pelo primeiro ano do João Junior, que completou 1 ano de casa em 10 de
              novembro. Ele faz parte do time Lolly, a house agency que faz o marketing do nosso ecossistema rodar.
              João chegou sem experiência na área e, de lá para cá, mostrou muita dedicação e vontade de evoluir:
              mudou de cargo, concluiu vários cursos e hoje ajuda a treinar quem está chegando ao time. Isso sem
              falar que é o nosso agitador oficial e expert em drinks.</p>

{pull("A gente apostou muito no potencial dele. Ele está sendo uma pessoa muito importante no nosso time, e esse 1 ano que ele completou aqui é muito especial para nós do time de marketing.", "Gaby Hakuna · Head da Lolly")}""",
)

M["resguardia"] = dict(
    arquivo="noticia-resguardia-experience.html", editoria="cattaverso", og="resguardia-experience.jpg",
    titulo="Resguardia Experience: uma manhã para desacelerar",
    descricao="Em novembro, a Resguardia reuniu profissionais da harmonização para uma manhã de yoga na Praia Brava, em Itajaí.",
    corpo=f"""{foto("resguardia-1.webp", "Aula de yoga ao ar livre com vista para o mar, na Resguardia Experience", "Resguardia Experience na Praia Brava, em Itajaí.", ar="16 / 9")}

            <p>Em novembro, a Resguardia, nosso braço de responsabilidade civil, reuniu profissionais na
              harmonização para uma manhã de yoga na Praia Brava, em Itajaí. A Resguardia Experience nasceu para
              ser um respiro na rotina de quem constrói o próprio consultório todos os dias, com aula ao ar livre e
              vista para o mar.</p>

            <p>Durante o encontro, a diretora operacional, Nathalie Dellayla, falou sobre a pressão por perfeição
              que existe na estética, muitas vezes vinda das próprias profissionais.</p>

{pull("A Resguardia quis promover esse evento justamente pra gente desacelerar, pra gente pensar mais na gente, pra gente se cuidar, porque se a nossa mente e o nosso coração não estiverem blindados, nada disso funciona.", "Nathalie Dellayla · Diretora operacional da Resguardia")}

{foto("resguardia-2.webp", "Resguardia Experience na Praia Brava", "", ar="603 / 1040", extra="; max-width: 320px; margin-left: auto; margin-right: auto")}

            <p>E vem mais por aí: a segunda edição já está nos planos.</p>""",
)

M["academia"] = dict(
    arquivo="noticia-academia-claude-para-dras.html", editoria="cattaverso", og="claude-para-dras.jpg",
    titulo="Academia da Independência lança o 1º app de conteúdos para harmonização",
    descricao="No workshop “Claude para Dras”, cerca de 90 doutoras saíram do zero com a gerente da própria clínica, e o encerramento trouxe o lançamento do Posta, Doutora!.",
    corpo=f"""{foto("claude-para-dras.webp", "Notebook com a transmissão do workshop Claude para Dras, conduzido por Gaby Hakuna", "Workshop “Claude para Dras”, ao vivo e online.", ar="16 / 9")}

            <p>No domingo, 22 de novembro, a Academia da Independência realizou o workshop “Claude para Dras”, um
              dia inteiro ao vivo e online com cerca de 90 doutoras. Para muitas, foi o primeiro contato de verdade
              com a inteligência artificial, e elas saíram do zero com a gerente da própria clínica, site publicado,
              atendimento e financeiro organizados.</p>

            <p>No encerramento, veio a novidade: o lançamento do Posta, Doutora!, app da Academia que entrega todos
              os dias uma ideia de post pronta para quem trabalha com harmonização.</p>

            <p>Por trás dos dois projetos está a Lolly, agência in house do ecossistema Cattani. A identidade visual
              foi criada por Solana Marques, e a Gaby Hakuna, além de conduzir as aulas, desenvolveu o sistema do
              app.</p>

{pull("Foi um grande desafio para mim, porque o workshop durou mais de sete horas e eu nunca tinha dado aula por tanto tempo. As doutoras gostaram bastante, e isso mostra que a Juk e as marcas do ecossistema estão sempre atualizadas com as tendências. Agora a gente vai fazer com mais frequência!", "Gaby Hakuna · CEO da Lolly")}

            <p>Fica o reconhecimento a todo o time!</p>""",
)

M["advm"] = dict(
    arquivo="noticia-advm-fim-do-caos.html", editoria="cattaverso", og="advm-fim-do-caos.jpg",
    titulo="ADVM: Fim do Caos reúne cerca de 60 advogados em Alphaville",
    descricao="Nos dias 6 e 7 de novembro, a Advocacia de Monopólio realizou a segunda edição do Fim do Caos na Casa do Storytelling, em Alphaville (SP).",
    corpo=f"""            <div class="dupla">
{foto("advm-fim-do-caos.webp", "Palestra no Fim do Caos, da Advocacia de Monopólio", "", ar="3 / 2")}
{foto("advm-guilherme.webp", "Foto em grupo no Fim do Caos", "", ar="3 / 2")}
            </div>

            <p>Nos dias 6 e 7 de novembro, a Advocacia de Monopólio, braço do ecossistema Cattani que ensina
              advogados a encontrarem seu território, realizou a segunda edição do Fim do Caos na Casa do
              Storytelling, em Alphaville (SP). Foram dois dias de imersão de porta fechada, com cerca de 60
              advogados de diferentes áreas.</p>

            <p>Os diretores da ADVM e palestrantes convidados conduziram a programação, cada um falando da área que
              opera no dia a dia: posicionamento, vendas, governança, eficiência e encantamento de cliente.</p>

            <p>Um dos pontos altos foram os depoimentos dos primeiros mentorados. Eles contaram como a doutrina
              mudou não só os resultados dos seus escritórios, mas também a forma como enxergam a própria
              carreira.</p>

{pull("O mais marcante desses dois dias foi ouvir os depoimentos dos mentorados, retratando não só a mudança de resultado nos seus escritórios, mas a mudança de mentalidade, o fato de eles terem verdadeiramente se encontrado. Isso tem muito mais valor do que qualquer faturamento isolado. Me mostrou que a nossa tese do monopólio tem sentido, tem vida e se sustenta de pé.", "Guilherme Cattani · Sócio da Advocacia de Monopólio")}

            <p>O caminho que os mentorados descreveram é o mesmo que a Juk percorreu para se tornar referência no
              seu território. Por isso, o aprendizado também volta para dentro de casa.</p>

{pull("Para o nosso ecossistema, o projeto tem um papel que vai além da mentoria. Ele nos ajuda a consolidar uma estrutura de marketing mais robusta e nos provoca a desenvolver continuamente o nosso método de gestão e operação, já que cada desafio trazido pelos mentorados volta para dentro da Juk como uma pergunta que nos obriga a revisar e aprimorar a forma como trabalhamos.", "Eduardo Matzenbacher · Diretor de Operações da Juk Cattani")}

            <p>Com duas edições realizadas em 2026, o evento se consolida como o lugar de quem quer construir uma
              advocacia com direção.</p>""",
)

# ---------------------------------------------------------------- asides da edição
ASIDES = {
    "movimento": """          <div class="block">
            <h5>O caso em etapas</h5>
            <ul class="lista">
              <li>Paciente aciona a <b>Patrulha do Consumidor</b></li>
              <li>Equipe grava por <b>cerca de 40 minutos</b> na clínica, mesmo com a recusa da profissional</li>
              <li><b>1º grau:</b> prevalece a liberdade de imprensa</li>
              <li><b>2º grau:</b> Record e Russomanno condenados, e reportagem retirada do ar</li>
              <li>Ação da paciente contra a profissional: <b>perdeu nas duas instâncias</b></li>
            </ul>
          </div>""",
    "prova-de-bastidor": """          <div class="block">
            <h5>O primeiro ano do assessorado</h5>
            <ul class="lista">
              <li><b>Dia seguinte:</b> boas-vindas e a pergunta do ano</li>
              <li><b>30º dia:</b> ele já sabe acionar a Juk?</li>
              <li><b>90 dias:</b> ele se afastou?</li>
              <li><b>9º mês:</b> balanço para a conversa de renovação</li>
              <li>Nenhum cliente novo passa <b>60 dias</b> sem ouvir da Juk</li>
            </ul>
          </div>
          <div class="block">
            <h5>Juk After: o novo formato</h5>
            <ul class="lista">
              <li><b>Outubro e novembro:</b> plantão todos os dias</li>
              <li><b>Dezembro:</b> somente sábados e domingos</li>
            </ul>
          </div>""",
    "a-juk-ouviu": """          <div class="block">
            <h5>O programa em números</h5>
            <div class="stats">
              <div class="stat"><b>6</b><span>encontros presenciais</span></div>
              <div class="stat"><b>15</b><span>dias entre um encontro e outro</span></div>
              <div class="stat"><b>~4h</b><span>de duração cada</span></div>
              <div class="stat"><b>jan–mar</b><span>de 2027</span></div>
            </div>
          </div>
          <div class="block">
            <h5>Quem conduz</h5>
            <ul class="lista">
              <li><b>Camila Schroeder</b> — sócia-diretora da LCM</li>
              <li><b>Marina Dias</b> — consultora da LCM</li>
            </ul>
          </div>""",
    "collab": """          <div class="block">
            <h5>Plantão do recesso</h5>
            <ul class="lista">
              <li><b>21, 22 e 23</b> de dezembro</li>
              <li><b>28, 29 e 30</b> de dezembro</li>
              <li>Sem atendimento em <b>24 e 31</b></li>
              <li>Retorno de todo o time em <b>4 de janeiro</b></li>
            </ul>
          </div>""",
    "voz-do-time": """          <div class="block">
            <h5>Também em Voz do Time</h5>
            <a class="link-box" href="materia.html">
              <b>HOFTV e a decisão de ter mídia própria</b>
              <span>Por Eduardo Matzenbacher, Diretor de Operações</span><br>
              <em>Ler artigo</em>
            </a>
          </div>""",
    "cattaverso": """          <div class="block">
            <h5>Nesta editoria</h5>
            <ul class="lista">
              <li><b>Lolly</b> — 1 ano de João no time</li>
              <li><b>Resguardia</b> — manhã de yoga na Praia Brava</li>
              <li><b>Academia da Independência</b> — Claude para Dras e o Posta, Doutora!</li>
              <li><b>ADVM</b> — Fim do Caos em Alphaville</li>
            </ul>
          </div>""",
}

# ordem das editorias na edição completa: (id, matérias, com aside?)
ORDEM = [
    ("movimento", ["ana", "novembro-azul"]),
    ("prova-de-bastidor", ["sucesso", "juk-after"]),
    ("a-juk-ouviu", ["liderancas"]),
    ("collab", ["recesso"]),
    ("voz-do-time", ["novos"]),
    ("elogios", ["elogios"]),
    ("confra", ["confra"]),
    ("cattaverso", ["joao", "resguardia", "academia", "advm"]),
]


def artigo(chave):
    m = M[chave]
    return f"""          <article class="artigo">
            <h3 class="titulo">{m['titulo']}</h3>

{m['corpo']}

{share(m['arquivo'], m['titulo'])}
          </article>"""


def editoria_head(eid):
    nome, sub = EDITORIAS[eid]
    return f"""      <div class="editoria-head">
        <h2>{nome}</h2>
        <p>{sub}</p>
      </div>"""


def bloco_aniversariantes():
    pessoas = []
    for ini, img, nome, data, area, texto in ANIVERSARIANTES:
        pessoas.append(f"""            <div class="pessoa">
              <div class="top">
                <span class="av">{ini}<img src="imagens/pessoas/{img}" alt="" onerror="this.style.display='none'"></span>
                <div><b>{nome}</b><span class="data">{data}{" · " + area if area else ""}</span></div>
              </div>
              <p>{texto}</p>
            </div>""")
    return f"""    <section class="editoria" id="aniversariantes">
{editoria_head("aniversariantes")}

      <div class="conteudo solo">
        <div>
          <div class="aniversariantes">
{chr(10).join(pessoas)}
          </div>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------- páginas
def pagina_edicao():
    secoes = []
    for eid, chaves in ORDEM:
        artigos = "\n\n".join(artigo(k) for k in chaves)
        if eid in ASIDES:
            conteudo = f"""      <div class="conteudo">
        <div>
{artigos}
        </div>

        <aside>
{ASIDES[eid]}
        </aside>
      </div>"""
        else:
            conteudo = f"""      <div class="conteudo solo">
        <div>
{artigos}
        </div>
      </div>"""
        secoes.append(f"""    <section class="editoria" id="{eid}">
{editoria_head(eid)}

{conteudo}
    </section>""")
    if ANIVERSARIANTES:
        secoes.append(bloco_aniversariantes())

    sumario = [
        ("materia.html", "HOFTV e a decisão de ter mídia própria", "Voz do Time"),
        ("#movimento", "Juk Cattani vence Record e Russomanno no TJSP e a ação do Novembro Azul", "Movimento Juk"),
        ("#prova-de-bastidor", "Sucesso do Cliente e o novo formato do Juk After", "Prova de Bastidor"),
        ("#a-juk-ouviu", "Juk Cattani investe em lideranças e começa 2027 com programa de formação", "A Juk Ouviu"),
        ("#collab", "Recesso com tranquilidade: plantão para as urgências dos clientes", "Collab do Mês"),
        ("#voz-do-time", "Boas-vindas a quem chegou em novembro", "Voz do Time"),
        ("#elogios", "Elogios de novembro", "Elogios do Mês"),
        ("#confra", "Confra Juk Cattani 2026: celebração e homenagens", "Confra"),
        ("#cattaverso", "1 ano de João, Resguardia Experience, o app da Academia e o Fim do Caos da ADVM", "Cattaverso"),
    ]
    if ANIVERSARIANTES:
        sumario.append(("#aniversariantes", "Feliz aniversário pra quem faz a Juk ser a Juk", "Aniversariantes"))
    itens = "\n".join(f"""        <li><a href="{h}">{t}</a>
          <small>— {s}</small>
        </li>""" for h, t, s in sumario)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — {ED} completa</title>
{FONTS}
  <style>{CSS_EDICAO}{CSS_EXTRA_EDICAO}  </style>
</head>

<body>
  <div class="sheet">

{strip()}

    <header class="masthead">
      <img class="logo" src="imagens/logo-zine-juk.webp" alt="ZINE JUK">
      <a class="back" href="index.html">← Voltar para a capa</a>
    </header>

{nav("edicao")}

    <section class="sumario">
      <h2>Nesta edição</h2>
      <p>{ED} · {MES} de {ANO}</p>
      <ol>
{itens}
      </ol>
    </section>

{chr(10).join(chr(10).join([s, ""]) for s in secoes)}
{cta("index.html", "Voltar para a capa")}

  </div>
{SCRIPT_SHARE}
</body>

</html>
"""


def pagina_noticia(chave):
    m = M[chave]
    nome_ed, sub_ed = EDITORIAS[m["editoria"]]
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{m['titulo']} — ZINE JUK</title>
{og_meta(m['titulo'], m['descricao'], m['arquivo'], m['og'])}
{FONTS}
  <style>{CSS_EDICAO}{CSS_EXTRA_EDICAO}  </style>
</head>

<body>
  <div class="sheet">

{strip("Juk Cattani")}

    <header class="masthead">
      <img class="logo" src="imagens/logo-zine-juk.webp" alt="ZINE JUK">
      <a class="back" href="edicao.html">← Ver a edição completa</a>
    </header>

{nav("noticia")}

    <section class="editoria">
      <div class="editoria-head">
        <h2>{nome_ed}</h2>
        <p>{sub_ed}</p>
      </div>

      <div class="conteudo solo">
        <div>
{artigo(chave)}
        </div>
      </div>
    </section>

{cta()}
  </div>
{SCRIPT_SHARE}
</body>

</html>
"""


def pagina_materia():
    titulo = "HOFTV e a decisão de ter mídia própria"
    desc = ("Na edição em que apresentamos o ecossistema, combinamos que cada frente ganharia um espaço aqui no "
            "jornal. Começo pela HOFTV porque ela ajuda a entender uma escolha estratégica que vai além dela: a "
            "decisão de construir a nossa própria mídia.")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — {titulo}</title>
{og_meta(titulo + " · Por Eduardo Matzenbacher", desc, "materia.html", "hoftv-midia-propria.jpg")}
{FONTS}
  <style>{CSS_MATERIA}{CSS_EXTRA_MATERIA}  </style>
</head>

<body>
  <div class="sheet">

{strip()}

    <header class="masthead">
      <img class="logo" src="imagens/logo-zine-juk.webp" alt="ZINE JUK">
      <a class="back" href="index.html">← Voltar para a capa</a>
    </header>

{nav("materia")}

    <div class="head">
      <div class="kicker">Voz do Time</div>
      <h1>{titulo}</h1>
      <p class="standfirst">{desc}</p>
      <div class="meta">
        <span>Por Eduardo Matzenbacher</span>
        <span class="dot"></span>
        <span>Diretor de Operações</span>
        <span class="dot"></span>
        <span>{MES} de {ANO}</span>
        <span class="dot"></span>
        <span>5 min de leitura</span>
      </div>
    </div>

    <figure class="photo">
      <img src="imagens/hoftv-eduardo.webp" alt="Eduardo Matzenbacher, Diretor de Operações"
        style="object-position: center 15%" onerror="this.parentNode.style.display='none'">
      <figcaption>Eduardo Matzenbacher, Diretor de Operações.</figcaption>
    </figure>

    <div class="body-grid">
      <article>
        <h2 id="tres-jeitos">Três jeitos de ser visto</h2>
        <p class="first">Toda empresa que quer ser lembrada pelo seu público tem basicamente três caminhos. O
          primeiro é pagar por espaço, com anúncios e impulsionamentos. O segundo é conquistar espaço, quando a
          imprensa fala dela ou um cliente indica um colega. O terceiro é construir o próprio espaço, com canais,
          programas e conteúdos que ela mesma produz e controla. Esse terceiro caminho é o que chamamos de mídia
          proprietária.</p>

        <p>Uma comparação ajuda. O anúncio funciona como um aluguel: a visibilidade dura enquanto você paga e some
          quando o pagamento para. Mídia proprietária se parece mais com construir a casa própria. No começo dá
          mais trabalho e exige constância, mas tudo o que se constrói fica com a gente: a audiência, a confiança e
          o repertório acumulado.</p>

        <h2 id="o-que-e">O que é a HOFTV</h2>
        <p>A HOFTV é o canal de infotenimento do ecossistema e une informação e entretenimento para o público da
          harmonização. Ela conversa com dentistas, biomédicas, farmacêuticas, enfermeiras e médicos sobre os
          temas que movimentam a profissão. Hoje tem dois programas principais. O CattaCast é o podcast em que o
          Guilherme recebe nomes de referência do mercado para falar de carreira, vendas, posicionamento e
          bastidores da estética, e já está no 14º episódio. O Jornal Nada Fantástico traz as notícias do setor
          com humor e análise, de regulação a tendências.</p>

        <p>O tom é mais irreverente que o de um escritório de advocacia, e isso é intencional. A Juk precisa
          transmitir segurança técnica e credibilidade. A HOFTV pode provocar, brincar e puxar conversa. Cada
          marca cumpre seu papel, e juntas elas alcançam o profissional em momentos diferentes.</p>

        <h2 id="numeros">A HOFTV em números</h2>
        <ul class="frentes">
          <li><b>19,5 mil inscritos</b> no YouTube e 116 vídeos publicados</li>
          <li><b>11,3 mil seguidores</b> no Instagram</li>
          <li>O episódio mais assistido, o <b>Jornal Nada Fantástico #02</b>, soma 47 mil visualizações</li>
          <li>O <b>Jornal Nada Fantástico #04</b>, sobre o CFO e as cirurgias estéticas para dentistas, chegou a
            12 mil</li>
          <li>Os episódios do <b>CattaCast</b> com Maria Thereza Morais, Valéria Dal Coll e Leandro Aguiari
            passaram de 9 mil visualizações cada</li>
        </ul>

        <p>Para um canal de nicho, falando com um público profissional específico, esses números mostram uma
          audiência que já existe e que escolhe nos acompanhar.</p>

        <h2 id="estrategico">Por que isso é estratégico para o grupo</h2>
        <p><b>A primeira porta do ecossistema.</b> Muita gente só procura um advogado quando o problema já chegou,
          mas antes disso já consome conteúdo. A HOFTV gera atenção e identificação nesse momento anterior, e é
          daí que nascem os primeiros contatos com a Academia, com a Resguardia e com a Juk.</p>

        <p><b>Mais autonomia para crescer.</b> A bio da HOFTV resume bem a ideia: “estética livre pra quem cansou
          de mídia comprada”. Quem depende só de anúncio fica com o crescimento preso ao orçamento e às regras de
          cada plataforma. Mesmo quando o conteúdo circula em redes de terceiros, a marca, os programas e a
          relação com quem assiste continuam sendo nossos.</p>

        <p><b>A nossa voz na conversa.</b> Os temas que afetam a harmonização são debatidos todos os dias em
          conselhos, tribunais e redes sociais. Com um canal próprio, participamos dessa conversa com a nossa voz,
          sem esperar que alguém nos dê espaço.</p>

        <p><b>Mídia como alavanca.</b> Os objetivos estratégicos da Juk se apoiam em quatro alavancas: Pessoas,
          Processos e Tecnologia, Mídia e Capital. A HOFTV é uma das peças centrais da alavanca Mídia.</p>

        <h2 id="cada-um">Onde cada um de nós entra</h2>
        <p>Quem está no atendimento, nos núcleos e no comercial ouve todos os dias as dúvidas reais dos
          profissionais da harmonização, e essas dúvidas são a melhor matéria-prima que um canal de conteúdo pode
          ter. Se você notou um assunto que se repete, uma pergunta que todo cliente faz ou um caso que daria uma
          boa história, leve para o time de Comunicação e Marketing, sempre preservando a identidade dos
          clientes.</p>

        <p>E fica o convite: siga a HOFTV, assista, comente e compartilhe com quem é da área. Cada inscrição e cada
          compartilhamento ajudam o canal a chegar mais longe.</p>

        <p>YouTube: <a href="https://youtube.com/@hoftvbr" target="_blank" rel="noopener">youtube.com/@hoftvbr</a><br>
          Instagram: <a href="https://instagram.com/hoftvbr" target="_blank" rel="noopener">instagram.com/hoftvbr</a></p>

        <div class="pull">
          <p>“Mídia própria cresce com constância, e a constância começa dentro de casa.”</p>
        </div>

        <div class="share-fim">
          <span>Compartilhar</span>
          <button class="share" type="button" data-url="{BASE_URL}materia.html" data-titulo="{titulo} · Por Eduardo Matzenbacher" title="Compartilhar esta matéria" aria-label="Compartilhar esta matéria">{SHARE_SVG}</button>
        </div>

        <div class="author">
          <span class="av">EM</span>
          <div>
            <b>Eduardo Matzenbacher</b>
            <small>Diretor de Operações · Juk Cattani</small>
          </div>
        </div>
      </article>

      <aside>
        <div class="block">
          <h4>Nesta matéria</h4>
          <ul class="toc">
            <li><a href="#tres-jeitos">Três jeitos de ser visto</a></li>
            <li><a href="#o-que-e">O que é a HOFTV</a></li>
            <li><a href="#numeros">A HOFTV em números</a></li>
            <li><a href="#estrategico">Por que isso é estratégico</a></li>
            <li><a href="#cada-um">Onde cada um de nós entra</a></li>
          </ul>
        </div>

        <div class="block">
          <h4>Três jeitos de ser visto</h4>
          <ul class="marcas">
            <li><b>Pagar por espaço</b>Anúncios e impulsionamentos.</li>
            <li><b>Conquistar espaço</b>A imprensa fala, um cliente indica.</li>
            <li><b>Construir o próprio espaço</b>Canais, programas e conteúdos nossos: a mídia proprietária.</li>
          </ul>
        </div>

        <div class="block">
          <h4>Siga a HOFTV</h4>
          <ul class="links-hoftv">
            <li><a href="https://youtube.com/@hoftvbr" target="_blank" rel="noopener">YouTube · @hoftvbr</a></li>
            <li><a href="https://instagram.com/hoftvbr" target="_blank" rel="noopener">Instagram · @hoftvbr</a></li>
          </ul>
        </div>
      </aside>
    </div>

    <section class="also">
      <h4>Leia também</h4>
      <div class="cols">
        <article class="col">
          <div class="thumb" style="background-image:url('imagens/ana-record-russomanno.webp'); background-position: center 30%"></div>
          <div class="kicker">Movimento Juk</div>
          <h3>Juk Cattani vence Record e Russomanno no TJSP</h3>
          <p>Ana Bittencourt garante indenização e a retirada da reportagem do ar.</p>
          <a class="more" href="noticia-ana-record-russomanno.html">Ler matéria</a>
        </article>

        <article class="col">
          <div class="thumb b" style="background-image:url('imagens/sucesso-do-cliente.webp'); background-position: center 40%"></div>
          <div class="kicker">Prova de Bastidor</div>
          <h3>Sucesso do Cliente acompanha o primeiro ano do assessorado</h3>
          <p>Marcos definidos e um sinal de saúde para cada cliente novo.</p>
          <a class="more" href="noticia-sucesso-do-cliente.html">Ler matéria</a>
        </article>

        <article class="col">
          <div class="thumb c" style="background-image:url('imagens/{capa_confra()}'); background-position: center 40%"></div>
          <div class="kicker">Confra</div>
          <h3>Confra Juk Cattani 2026</h3>
          <p>Celebração, roda de pagode e troféus para quem completou anos de casa.</p>
          <a class="more" href="noticia-confra-2026.html">Ler matéria</a>
        </article>
      </div>
    </section>

{cta()}

  </div>
{SCRIPT_SHARE}
</body>

</html>
"""


def capa_confra():
    fotos = sorted((RAIZ / "imagens").glob("confra-*.webp"))
    return fotos[0].name if fotos else "confra-01.webp"


def pagina_capa():
    def nota(kicker, titulo, href, texto):
        return f"""          <div class="note">
            <div class="kicker">{kicker}</div>
            <h4><a href="{href}">{titulo}</a></h4>
            <p>{texto}</p>
          </div>"""

    notas = "\n".join([
        nota("A Juk Ouviu", "Juk Cattani investe em lideranças e começa 2027 com programa de formação",
             "noticia-programa-de-liderancas.html",
             "Seis encontros presenciais, entre janeiro e março, vão preparar os líderes do escritório com foco "
             "em pessoas, resultados e cultura."),
        nota("Prova de Bastidor", "Juk After testa novo modelo de plantão a partir de dezembro",
             "noticia-juk-after-fins-de-semana.html",
             "Depois de dois meses com plantões diários, o atendimento fora do expediente passa a acontecer "
             "somente aos sábados e domingos."),
        nota("Collab do Mês", "Recesso com tranquilidade: plantão para as urgências dos clientes",
             "noticia-recesso-plantao.html",
             "Entre 21 de dezembro e 3 de janeiro, boa parte do time entra em recesso, e a Juk garante "
             "atendimento ao que não pode esperar."),
        nota("Movimento Juk", "Novembro Azul: quando a prevenção também se fala em pequenos gestos",
             "noticia-novembro-azul.html",
             "Cada colaborador recebeu um bilhete com um bombom, lembrando a importância do cuidado preventivo "
             "com a saúde do homem."),
        nota("Voz do Time", "Boas-vindas a quem chegou em novembro", "noticia-boas-vindas-novembro.html",
             "Quatro novos colaboradores reforçam o Núcleo Trabalhista, a Controladoria e o RH."),
        nota("Cattaverso", "ADVM: Fim do Caos reúne cerca de 60 advogados em Alphaville",
             "noticia-advm-fim-do-caos.html",
             "Dois dias de imersão de porta fechada, com depoimentos dos primeiros mentorados."),
        nota("Cattaverso", "Resguardia Experience: uma manhã para desacelerar", "noticia-resguardia-experience.html",
             "Uma manhã de yoga na Praia Brava, em Itajaí, para profissionais da harmonização."),
        nota("Elogios do Mês", "Elogios de novembro", "noticia-elogios-de-novembro.html",
             "O ranking individual de menções dos clientes em novembro."),
        nota("Cattaverso", "1 ano de João no time", "noticia-joao-1-ano.html",
             "João Junior completou 1 ano de casa em 10 de novembro no time Lolly, a house agency que faz o "
             "marketing do nosso ecossistema rodar."),
        nota("Cattaverso", "Academia da Independência lança o 1º app de conteúdos para harmonização",
             "noticia-academia-claude-para-dras.html",
             "No workshop “Claude para Dras”, cerca de 90 doutoras tiveram um dia inteiro com IA, e o "
             "encerramento trouxe o Posta, Doutora!."),
    ])

    aniv = ""
    if ANIVERSARIANTES:
        pessoas = "\n".join(
            f"""            <li><span class="av">{ini}<img src="imagens/pessoas/{img}" alt="" onerror="this.style.display='none'"></span>
              <div>{nome} <small>{data}{" · " + area if area else ""}</small></div>
            </li>""" for ini, img, nome, data, area, _ in ANIVERSARIANTES)
        aniv = f"""
        <div class="block">
          <h4>Aniversariantes de {MES.lower()}</h4>
          <ul class="people">
{pessoas}
          </ul>
        </div>
"""

    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — {ED}</title>
{og_meta("ZINE JUK — " + ED, "O jornal de quem faz a Juk. " + MES + " de " + ANO + ".", "index.html", "ana-record-russomanno.jpg")}
{FONTS}
  <style>{CSS_CAPA}{CSS_EXTRA_CAPA}  </style>
</head>

<body>
  <div class="sheet">

{strip()}

    <header class="masthead">
      <img class="logo" src="imagens/logo-zine-juk.webp" alt="ZINE JUK">

      <div class="masthead-meta">
        <h1>O jornal de quem faz a Juk</h1>
        <p>Voz do time, bastidores com prova, conquistas fora da própria função e as novidades do ecossistema
          Cattani. Esta é a nossa terceira edição.</p>
      </div>
    </header>

{nav("capa")}

    <div class="grid">
      <main class="main">
        <div class="kicker">Movimento Juk</div>
        <a class="lead-link" href="noticia-ana-record-russomanno.html">
          <h2 class="lead-title">Juk Cattani vence Record e Russomanno no TJSP e garante a retirada de reportagem do ar</h2>
        </a>
        <p class="standfirst">A nossa pitbull Ana Bittencourt consegue indenização a uma cliente da Juk exposta pela
          Patrulha do Consumidor.</p>
        <p class="byline">Movimento Juk · 3 min de leitura</p>

        <figure class="photo">
          <img src="imagens/ana-record-russomanno.webp" alt="Ana Bittencourt, advogada líder do núcleo Velozes e Furiosos" style="object-position: center 80%" onerror="this.parentNode.style.display='none'">
          <figcaption>Ana Bittencourt, advogada líder do núcleo Velozes e Furiosos.</figcaption>
        </figure>

        <div class="hr"></div>

        <div class="cols">
          <article class="col">
            <a class="thumb" href="materia.html" style="background-image:url('imagens/hoftv-eduardo.webp'); background-position: center 30%" aria-label="HOFTV"></a>
            <div class="kicker">Voz do Time</div>
            <h3>HOFTV e a decisão de ter mídia própria</h3>
            <p>Eduardo Matzenbacher explica por que a Juk escolheu construir o próprio espaço, e onde cada um de
              nós entra.</p>
            <a class="more" href="materia.html">Ler artigo</a>
          </article>

          <article class="col">
            <a class="thumb b" href="noticia-sucesso-do-cliente.html" style="background-image:url('imagens/sucesso-do-cliente.webp'); background-position: center 40%" aria-label="Sucesso do Cliente"></a>
            <div class="kicker">Prova de Bastidor</div>
            <h3>Relacionamento cria fluxo para acompanhar o primeiro ano do assessorado</h3>
            <p>Nenhum cliente novo passa 60 dias sem ouvir da Juk por iniciativa da Juk.</p>
            <a class="more" href="noticia-sucesso-do-cliente.html">Ler matéria</a>
          </article>

          <article class="col">
            <a class="thumb c" href="noticia-confra-2026.html" style="background-image:url('imagens/{capa_confra()}'); background-position: center 40%" aria-label="Confra Juk 2026"></a>
            <div class="kicker">Confra</div>
            <h3>Confra Juk Cattani 2026: celebração e homenagens</h3>
            <p>Presentes, drinks, roda de pagode e troféus para quem completou anos de casa.</p>
            <a class="more" href="noticia-confra-2026.html">Ver galeria</a>
          </article>
        </div>

        <div class="hr"></div>

        <div class="strip-notes">
{notas}
        </div>
      </main>

      <aside class="rail">
        <div class="block">
          <h4>Mural</h4>
          <figure class="mural">
            <img src="imagens/guilherme-cecilia.webp" alt="Guilherme Cattani com a filha Cecília no colo, na Confra Juk 2026" onerror="this.parentNode.style.display='none'">
          </figure>
          <p class="mural-texto">Nosso fundador com a pequena Cecília, que participou de sua primeira
            confraternização da Juk. <a href="noticia-confra-2026.html">Veja como foi.</a></p>
        </div>

        <div class="block">
          <h4>Frase da edição</h4>
          <div class="quote">
            <p>“Estratégia e coragem fizeram com que esse caso desse certo.”</p>
            <div class="who">Ana Bittencourt · Advogada líder do núcleo Velozes e Furiosos</div>
          </div>
        </div>

        <div class="block">
          <h4>{MES} em números</h4>
          <div class="stats">
            <div class="stat"><b>4</b><span>novos colaboradores no time</span></div>
            <div class="stat"><b>6</b><span>Jukers homenageados por tempo de casa</span></div>
            <div class="stat"><b>~60</b><span>advogados no Fim do Caos, da ADVM</span></div>
            <div class="stat"><b>19,5 mil</b><span>inscritos da HOFTV no YouTube</span></div>
          </div>
        </div>
{aniv}
        <div class="block">
          <h4>Canal direto</h4>
          <div class="direct">
            <b>Ouvidoria do Catta</b>
            Informações, elogios ou reclamações direto para o Guilherme, com ou sem identificação.<br>
            <a href="https://guilhermecattani.com.br/ouvidoria" target="_blank" rel="noopener">guilhermecattani.com.br/ouvidoria</a>
          </div>
        </div>
      </aside>
    </div>

{cta()}

  </div>
</body>

</html>
"""


def redirect(arquivo, nn):
    """Notícia de edição anterior que ficou na raiz -> redireciona para edicoes/NN/."""
    destino = f"edicoes/{nn}/{arquivo}"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — Edição #{nn}</title>
  <link rel="canonical" href="{BASE_URL}{destino}">
  <meta http-equiv="refresh" content="0; url={destino}">
  <script>location.replace('{destino}' + location.hash);</script>
</head>

<body>
  <p>Esta matéria faz parte da Edição #{nn}. <a href="{destino}">Clique aqui se não for redirecionado.</a></p>
</body>

</html>
"""


def main():
    if not (ED02 / "index.html").exists():
        raise SystemExit("Antes, arquive a Edição #02:  python ferramentas/arquivar_edicao.py 02")
    novas = {m["arquivo"] for m in M.values()}
    saida = {
        "index.html": pagina_capa(),
        "edicao.html": pagina_edicao(),
        "materia.html": pagina_materia(),
    }
    for k in M:
        saida[M[k]["arquivo"]] = pagina_noticia(k)
    # notícias de edições anteriores que ficaram na raiz viram redirecionamento
    for nn, pasta in (("01", ED01), ("02", ED02)):
        for f in sorted(pasta.glob("noticia-*.html")):
            if f.name not in novas:
                saida[f.name] = redirect(f.name, nn)

    for nome, html in saida.items():
        (RAIZ / nome).write_text(html, encoding="utf-8", newline="\n")
        print("ok", nome)


if __name__ == "__main__":
    main()
