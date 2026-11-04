# -*- coding: utf-8 -*-
"""Gera as páginas da Edição #02 do ZINE JUK na raiz do projeto.

Os estilos são lidos dos arquivos arquivados em edicoes/01/, então o script
pode ser rodado quantas vezes for preciso (ele sobrescreve só a raiz).

Uso:  python ferramentas/gerar_edicao02.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQ = RAIZ / "edicoes" / "01"
BASE_URL = "https://jukcattani.com.br/zinejuk/"

ED = "Edição #02"
MES = "Outubro"
ANO = "2026"
STRIP_ED = f"{ED} — {MES} / {ANO}"
FOOTER_ED = f"ZINE JUK · {ED} · {MES} de {ANO}"
PROX_ED = "Edição #03"
PAUTAS = "https://jukcattani.com.br/pautas/"


def css_de(nome):
    txt = (ARQ / nome).read_text(encoding="utf-8")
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

    .rostos {
      list-style: none;
      margin: 6px 0 26px;
      padding: 0;
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 18px 14px;
    }

    .rostos li {
      width: 120px;
      text-align: center;
      font-size: 11.5px;
      line-height: 1.4;
      color: var(--muted);
    }

    .rostos .av {
      width: 76px;
      height: 76px;
      margin: 0 auto 9px;
      border-radius: 50%;
      background: var(--navy);
      color: var(--gold);
      display: grid;
      place-items: center;
      font-size: 18px;
      font-weight: 700;
      position: relative;
      overflow: hidden;
      border: 3px solid var(--gold-soft);
    }

    .rostos .av img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }

    .rostos b {
      display: block;
      font-size: 13px;
      color: var(--navy-deep);
    }

    .assina-carta {
      margin-top: 26px;
      padding-top: 16px;
      border-top: 1px solid var(--rule);
    }

    .assina-carta b {
      display: block;
      font-family: 'Fraunces', serif;
      font-size: 19px;
      color: var(--navy-deep);
    }

    .assina-carta small {
      font-size: 12.5px;
      color: var(--muted);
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
    "prova-de-bastidor": ("Prova de Bastidor", "Conquista de bastidor, com prova e técnica."),
    "collab": ("Collab do Mês", "Quando áreas diferentes se juntam para construir algo novo."),
    "ai-tu-veio": ("Aí Tu Veio", "Celebra quem resolveu algo fora da própria função, evitou um perrengue ou "
                   "teve uma iniciativa que merece ser exaltada."),
    "movimento": ("Movimento Juk", "O que o nosso trabalho provoca lá fora."),
    "a-juk-ouviu": ("A Juk Ouviu", "O que o time trouxe, e o que já mudou por causa disso."),
    "elogios": ("Elogios do Mês", "Quem os clientes fizeram questão de lembrar pelo nome."),
    "aniversariantes": ("Feliz aniversário pra quem faz a Juk ser a Juk", f"Aniversariantes de {MES.lower()}."),
    "voz-do-time": ("Voz do Time", "Carta da editora."),
}

NAV = [
    ("Capa", "index.html", "index.html"),
    ("Voz do Time", "materia.html", "materia.html"),
    ("Prova de Bastidor", "#prova-de-bastidor", "edicao.html#prova-de-bastidor"),
    ("Collab do Mês", "#collab", "edicao.html#collab"),
    ("Aí Tu Veio", "#ai-tu-veio", "edicao.html#ai-tu-veio"),
    ("Movimento Juk", "#movimento", "edicao.html#movimento"),
    ("A Juk Ouviu", "#a-juk-ouviu", "edicao.html#a-juk-ouviu"),
    ("Elogios do Mês", "#elogios", "edicao.html#elogios"),
    ("Aniversariantes", "#aniversariantes", "edicao.html#aniversariantes"),
]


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
      <span><a href="edicoes/01/index.html" style="color:inherit">Edição anterior: #01</a></span>
    </div>"""


def cta(botao_href="edicao.html", botao_txt="Ler a edição completa"):
    return f"""    <section class="cta">
      <div>
        <h5>Tem pauta para a {PROX_ED}?</h5>
        <p>Conta pra gente: uma conquista de bastidor, uma boa notícia do seu núcleo ou alguém que merece um
          "aí tu veio". Envie pela <a href="{PAUTAS}" target="_blank" rel="noopener">página de pautas</a>.</p>
      </div>
      <a class="btn" href="{botao_href}">{botao_txt}</a>
    </section>

    <footer>
      <span>{FOOTER_ED}</span>
      <span>Jornal interno da Juk Cattani</span>
    </footer>"""


def esc_attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def share(arquivo, titulo):
    return f"""            <div class="share-fim">
              <span>Compartilhar</span>
              <button class="share" type="button" data-url="{BASE_URL}{arquivo}" data-titulo="{esc_attr(titulo)}" title="Compartilhar esta matéria" aria-label="Compartilhar esta matéria">{SHARE_SVG}</button>
            </div>"""


def foto(src, alt, legenda, classe="photo", estilo="", img_estilo=""):
    st = f' style="{estilo}"' if estilo else ""
    ist = f' style="{img_estilo}"' if img_estilo else ""
    return f"""            <figure class="{classe}"{st}>
              <img src="imagens/{src}" alt="{esc_attr(alt)}"{ist} onerror="this.style.display='none'">
              <figcaption>{legenda}</figcaption>
            </figure>"""


def og_meta(titulo, descricao, arquivo, og_img):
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


# ---------------------------------------------------------------- matérias
# Cada matéria: arquivo, editoria, titulo, descricao (og), og (imagem og), corpo (HTML sem título/compartilhar)
M = {}

M["juk-after"] = dict(
    arquivo="noticia-juk-after.html", editoria="prova-de-bastidor", og="juk-after.jpg",
    titulo="Juk After: porque o problema não espera o horário comercial",
    descricao="Novo plantão cobre noites e fins de semana para que quem procura a Juk seja atendido na hora em que precisa.",
    corpo=f"""            <p class="linha-fina">Novo plantão cobre noites e fins de semana para que quem procura a Juk seja
              atendido na hora em que precisa.</p>

{foto("juk-after.webp", "Time que se reveza no plantão do Juk After", "Time que se reveza no plantão do Juk After.", classe="photo card", estilo="--ar: 16 / 9")}

            <p>Quem chama a Juk pelo WhatsApp costuma chegar com o interesse lá em cima. Viu um post no Instagram
              ou um anúncio e resolveu perguntar na hora. Entre janeiro e agosto, mais de mil pessoas procuraram o
              escritório assim, por iniciativa própria. Boa parte dessas mensagens chega à noite e nos fins de
              semana, fora do horário comercial, e acabava esperando o próximo expediente para receber resposta.</p>

            <p>O padrão apareceu numa leitura de quase 3 mil conversas do Digisac feita pelo marketing e levada ao
              Comitê de Receita. Diretoria, comercial e administração assumiram a tarefa de estruturar um sistema
              de plantão, que já vem mostrando resultado.</p>

            <h4>Como funciona</h4>

            <p>O plantão funciona de segunda a sexta, das 18h às 22h, e em período integral aos sábados e domingos.
              O time se reveza em rodízio, e quem está de plantão atende o lead na hora, entende o caso e já agenda
              a reunião com o especialista. Assim a conversa começa enquanto a dúvida ainda está fresca, e o lead
              chega à reunião qualificado e com horário marcado.</p>

            <p>Em pouco mais de um mês de teste, o Juk After gerou a venda de duas assessorias e de um pacote de
              documentos, em conversas que começaram em horários nos quais a mensagem antes ficaria parada até o
              dia seguinte.</p>

            <div class="pull">
              <p>“É um programa que já apresentou resultado a curto prazo, principalmente no que concerne ao
                atendimento aos finais de semana, que impactaram na contratação de duas assessorias ainda neste
                mês.”</p>
              <span>Gabriel Bellini · Head de Relações com o Mercado</span>
            </div>

            <p>Por trás de cada mensagem que chega às nove da noite ou num domingo, quase sempre existe alguém com
              uma preocupação real, que não escolhe hora para aparecer. Para a Juk, responder nesse momento é uma
              forma de dizer a essa pessoa que o problema dela foi ouvido.</p>

            <p>O próximo passo é acompanhar o plantão ao longo dos meses e entender como ele muda a experiência de
              quem procura a gente fora do expediente.</p>""",
)

M["boas-vindas"] = dict(
    arquivo="noticia-boas-vindas.html", editoria="collab", og="boas-vindas.jpg",
    titulo="Boas-vindas à Juk com nova cara",
    descricao="Logo após o fechamento da venda, o novo assessorado recebe uma página com material de boas-vindas para orientar os primeiros passos.",
    corpo=f"""{foto("boas-vindas.webp", "Página de boas-vindas dos novos assessorados da Juk", "A nova página de boas-vindas que o assessorado recebe logo após a venda.", classe="photo card", estilo="--ar: 16 / 9")}

            <p>Uma mudança muito esperada já está em atividade: a reestruturação das boas-vindas dos novos
              assessorados da Juk, feita pelo Relacionamento, com o suporte do Marketing.</p>

            <p>Agora, logo após o fechamento da venda, o cliente recebe acesso a uma página com material de
              boas-vindas para orientar os primeiros passos e esclarecer dúvidas, preenchendo o intervalo até a
              reunião inicial.</p>

            <p>A etapa ganhou fluxo e agenda próprios. Desde o primeiro dia, o assessorado conhece o canal do
              Relacionamento, facilitando os próximos contatos, como relatórios, comunicados e pesquisas.</p>

            <p>A mudança faz parte das melhorias identificadas no mapa da jornada do cliente. Para Tatiana Cotrim,
              head de Relacionamento, esses ajustes reforçam os controles internos e:</p>

            <div class="pull">
              <p>“Podem fazer grande diferença na percepção dos nossos assessorados sobre os serviços e sobre o
                valor que entregamos.”</p>
              <span>Tatiana Cotrim · Head de Relacionamento</span>
            </div>""",
)

M["assessoria-ativa"] = dict(
    arquivo="noticia-assessoria-ativa.html", editoria="ai-tu-veio", og="assessoria-ativa.jpg",
    titulo="Assessoria Ativa da Juk passa a preparar advogados para o primeiro contato com o cliente",
    descricao="Desde outubro, os advogados da Juk Cattani chegam à primeira conversa com um cliente novo já sabendo com quem vão falar.",
    corpo=f"""{foto("assessoria-ativa.webp", "Integrantes do squad Assessoria Ativa diante da janela do escritório", "Squad Assessoria Ativa.", classe="photo card", estilo="--ar: 4 / 3")}

            <p>Desde outubro, os advogados da Juk Cattani chegam à primeira conversa com um cliente novo já sabendo
              com quem vão falar. A Assessoria Ativa implantou um procedimento que não existia até então: a cada
              cliente que entra, o grupo dos advogados recebe um resumo com o perfil da clínica, o cenário atual do
              negócio e os pontos de atenção para cada núcleo. A iniciativa é conduzida por Janaína Amorim, líder
              do squad Assessoria Ativa.</p>

            <p>A mudança surgiu de uma lacuna percebida no dia a dia. Na reunião inicial, o time preenche com o
              cliente uma ficha de anamnese, que fica salva na pasta dele, mas nem sempre os advogados consultavam
              o documento antes do primeiro contato. A partir de uma sugestão do diretor de operações, Eduardo
              Matzenbacher, Janaína montou com a analista jurídica Anyelle Mendes um modelo de mensagem que reúne
              o essencial de cada cliente.</p>

            <p>O resumo mostra quem são os profissionais da clínica, como ela está estruturada, quais desafios
              enfrenta e o que cada núcleo deve priorizar. Também indica o canal de contato e o advogado
              responsável.</p>

            <h4>O que muda para os núcleos</h4>

            <ul class="rostos">
              <li><span class="av">AM<img src="imagens/pessoas/anyelle-mendes.webp" alt="" onerror="this.style.display='none'"></span><b>Anyelle Mendes</b>Analista jurídica</li>
              <li><span class="av">AB<img src="imagens/pessoas/ana-bittencourt.webp" alt="" onerror="this.style.display='none'"></span><b>Ana Bittencourt</b>Líder · Velozes e Furiosos</li>
              <li><span class="av">MB<img src="imagens/pessoas/monique-bitencourt.webp" alt="" onerror="this.style.display='none'"></span><b>Monique Bitencourt</b>Advogada · ATP</li>
              <li><span class="av">BV<img src="imagens/pessoas/brunna-viana.webp" alt="" onerror="this.style.display='none'"></span><b>Brunna Viana</b>Advogada · ATP</li>
              <li><span class="av">GQ<img src="imagens/pessoas/gabriela-saling.webp" alt="" onerror="this.style.display='none'"></span><b>Gabriela Saling Queiroz</b>Advogada · ATP</li>
              <li><span class="av">MG<img src="imagens/pessoas/maite-guerra.webp" alt="" onerror="this.style.display='none'"></span><b>Maitê Guerra</b>Líder · ATP</li>
            </ul>

            <p>Para Ana Bittencourt, advogada líder do núcleo Velozes e Furiosos, o resumo não substitui a escuta,
              mas encurta o caminho. “Cada cliente é bem complexo e a gente precisa ouvir ele para entender mais
              profundamente, mas o resumo dá um panorama e prepara os advogados para o primeiro contato”,
              afirma.</p>

            <p>No núcleo ATP, a advogada Monique Bitencourt destaca o quanto conhecer o perfil do cliente pesa na
              comunicação. Para ela, o resumo “é genial, porque passa para nós advogados um panorama bem amplo de
              quais os perfis dos clientes, o que eles esperam, como cada um reage”. Segundo Monique, com os
              clientes novos que chegaram ao núcleo desde então, “tudo fluiu perfeitamente na comunicação e na
              entrega dos serviços”.</p>

            <p>Brunna Viana, também do ATP, conta que o resumo fez diferença no atendimento de um cliente que
              exigia retornos rápidos. Ao ler o perfil, soube que eram pessoas diretas e práticas, e ajustou a
              abordagem. “Eu não perdi muito tempo na apresentação e primeiro contato, como sempre faço com os
              clientes, já fui direto ao ponto. Isso com certeza deu uma boa impressão a eles, sabendo que todo
              escritório teve conhecimento de quem e como são”, diz.</p>

            <div class="pull">
              <p>“Eu sempre dou uma lida em todos os resumos, mesmo de outros núcleos. Para mim, é muito importante
                saber o perfil total de nossos clientes e como está o panorama de nossos atendidos, ajuda a
                entender, inclusive, como está nosso mercado!”</p>
              <span>Brunna Viana · Advogada do núcleo ATP</span>
            </div>

            <p>Do mesmo núcleo, a advogada Gabriela Saling Queiroz conta que o resumo ajudou na elaboração de
              termos para uma clínica cuja proprietária é bastante exigente e tem preferências muito específicas em
              relação aos documentos. Pelo resumo, ela pôde entender o momento da clínica, suas particularidades e
              o cuidado necessário na elaboração dos materiais. “Com essas informações prévias, conseguimos
              direcionar melhor o trabalho, ter mais clareza sobre o que o cliente espera e oferecer um atendimento
              mais alinhado à sua realidade, evitando abordagens genéricas”, afirma.</p>

            <p>A líder do núcleo ATP, Maitê Guerra, resume a recepção da iniciativa: “Amei e já elogiei as meninas
              pela iniciativa.”</p>""",
)

M["treinamento-claude"] = dict(
    arquivo="noticia-treinamento-claude.html", editoria="ai-tu-veio", og="treinamento-claude.jpg",
    titulo="Conhecimento compartilhado em treinamento agiliza rotina do Relacionamento",
    descricao="O treinamento interno “Claude aplicado à advocacia” já trouxe melhorias para o time de Relacionamento.",
    corpo=f"""{foto("tati-cotrim.webp", "Tatiana Cotrim, head de Relacionamento", "Tatiana Cotrim, head de Relacionamento.")}

            <p>O treinamento interno “Claude aplicado à advocacia”, conduzido por Tammy Silva dos Santos em 24 de
              setembro, já trouxe melhorias para o time de Relacionamento. A equipe aplicou o que aprendeu para
              simplificar a produção de auditorias e relatórios e reduzir o retrabalho com formatação.</p>

            <p>Antes, os documentos passavam por várias revisões para ajustar o padrão e facilitar a leitura.
              Agora, o time reúne os materiais e recebe uma versão já estruturada, com mais tempo para se dedicar
              ao conteúdo.</p>

            <div class="pull">
              <p>“Otimizou o tempo do time reunindo tudo o que costumamos fazer nesse tipo de tarefa.”</p>
              <span>Tatiana Cotrim · Head de Relacionamento</span>
            </div>

            <p>A mudança foi viabilizada pela criação de três skills no Claude, que padronizam tarefas
              recorrentes. A última delas também poderá ser utilizada por outras equipes do escritório para
              organizar falas, compromissos e encaminhamentos, ampliando o alcance do aprendizado
              compartilhado.</p>

            <div class="callout">
              <h4>As três skills</h4>
              <ul>
                <li>Auditoria de casos</li>
                <li>Relatório mensal da CIC (Central de Inteligência do Cliente)</li>
                <li>Relatório de reuniões, que pode ser usado por outras equipes</li>
              </ul>
            </div>""",
)

M["caixa"] = dict(
    arquivo="noticia-caixa-volta-a-respirar.html", editoria="movimento", og="caixa-volta-a-respirar.jpg",
    titulo="Quando o caixa volta a respirar graças à Juk",
    descricao="Um plano de ação construído a partir de uma conversa franca devolveu fôlego financeiro a um cliente e mostra como o olhar da Juk alcança a saúde do negócio.",
    corpo="""            <p class="linha-fina">Um plano de ação construído a partir de uma conversa franca devolveu fôlego
              financeiro a um cliente e mostra como o olhar da Juk alcança a saúde do negócio.</p>

""" + foto("caixa-volta-a-respirar.webp", "Brunna Letícia, advogada da Juk", "Brunna Letícia, advogada da Juk.", classe="photo card", estilo="--ar: 16 / 9") + """

            <p>No fim do ano passado, um dos clientes mais importantes da Juk vivia um momento de preocupação.
              Depois de alguns anos de operação, a inadimplência pesava no caixa e o cenário pedia atenção. Ele
              decidiu abrir os números com o escritório, e foi a partir dessa conversa que o Núcleo ATP estruturou
              um plano de ação junto com a equipe.</p>

            <p>A advogada Brunna Letícia conta que o primeiro passo foi olhar para a origem do problema. Os
              contratos foram revistos e passaram a prever cobrança por módulo, conforme a previsão legal. A multa
              foi ajustada aos parâmetros que o Judiciário costuma acolher, o que trouxe mais segurança na hora de
              cobrar.</p>

            <p>Com a base contratual reorganizada, vieram as ações práticas: um mutirão de cobrança, o
              acompanhamento semanal dos devedores e a condução dos processos, que resultaram em sentenças
              procedentes e bloqueio de contas. A partir daí, os próprios devedores passaram a procurar o cliente
              para fechar acordo.</p>

            <p>Na reunião mensal de outubro, veio o retorno. O cliente fez questão de contar que o caixa começou a
              mudar, com entradas significativas frente às inadimplências. As brechas que alimentavam o problema
              foram fechadas, e o resultado aparece onde ele mais sente: no dia a dia financeiro da empresa.</p>

            <div class="callout">
              <h4>Fica o agradecimento</h4>
              <p>Obrigada, Brunna, por trazer essa história para o Zine. Ela mostra, na prática, o que significa
                lutar pelos negócios mais valiosos e respeitados da harmonização.</p>
            </div>""",
)

M["denuncia"] = dict(
    arquivo="noticia-denuncia-arquivada.html", editoria="movimento", og="denuncia-arquivada.jpg",
    titulo="Contrato bem-feito, denúncia arquivada",
    descricao="A comissão de ética do Conselho Regional de Odontologia acolheu integralmente a defesa conduzida pelo Núcleo Home e opinou pelo arquivamento de uma denúncia contra uma clínica cliente da Juk.",
    corpo=f"""{foto("denuncia-arquivada.webp", "Escultura de rosto pedindo silêncio diante da janela do escritório, com a cidade ao fundo", "Uma cláusula escrita desde o início falou mais alto no CRO.", classe="photo card", estilo="--ar: 3213 / 2304")}

            <p>Em outubro, uma das vitórias que fizeram o time vibrar veio do Conselho Regional de Odontologia. A
              comissão de ética acolheu integralmente a defesa conduzida pelo time do Núcleo Home e opinou pelo
              arquivamento de uma denúncia contra uma clínica cliente da Juk.</p>

            <p>A paciente tinha feito a consulta inicial com uma profissional e, no dia do procedimento, foi
              atendida por outra. Sentiu-se lesada e levou o caso ao CRO, que poderia ter aberto processo contra a
              profissional da consulta.</p>

            <p>O que decidiu o caso foi um detalhe que estava no contrato desde o início. Uma cláusula informava
              que a clínica é multidisciplinar e que o procedimento poderia ser feito por mais de um profissional.
              O Conselho também levou em conta que a paciente aceitou o atendimento com outra pessoa e ficou
              satisfeita com o resultado.</p>

            <p>O cliente comemorou nas redes e fez questão de agradecer ao time da Juk, especialmente à head do
              time, nossa diva Joanna Holthausen.</p>

            <div class="callout">
              <h4>Fica o reconhecimento</h4>
              <p>É o tipo de vitória que começa muito antes da defesa, com um documento escrito para proteger o
                negócio quando ele mais precisa. Parabéns, time!</p>
            </div>""",
)

M["outubro-rosa"] = dict(
    arquivo="noticia-outubro-rosa.html", editoria="movimento", og="outubro-rosa.jpg",
    titulo="Outubro Rosa leva conversa sobre prevenção para dentro da Juk",
    descricao="Em 13 de outubro, a Juk recebeu a palestra “A prevenção é o treino para a Vida”, sobre câncer de mama e do colo do útero.",
    corpo=f"""{foto("outubro-rosa.webp", "Palestra de Outubro Rosa na Juk Cattani", "Palestra “A prevenção é o treino para a Vida”, com voluntárias da Rede Feminina de Combate ao Câncer de Balneário Camboriú.", classe="photo card", estilo="--ar: 16 / 9")}

            <p>Em 13 de outubro, a Juk recebeu a palestra “A prevenção é o treino para a Vida”, sobre câncer de
              mama e do colo do útero. Conduzida por Juliane e Jane, voluntárias da Rede Feminina de Combate ao
              Câncer de Balneário Camboriú, a conversa reuniu cerca de 40 colaboradores, no auditório do 22º andar
              e remotamente.</p>

            <p>As palestrantes abordaram a importância do diagnóstico precoce, do autoconhecimento das mamas e da
              atenção a sinais como nódulos, alterações na pele, secreção e mudanças no formato.</p>

            <p>Também reforçaram os exames de rotina, como a mamografia conforme orientação médica, e hábitos de
              prevenção: alimentação equilibrada, atividade física e redução do consumo de álcool e cigarro. Ao
              final, apresentaram os serviços gratuitos da Rede Feminina à comunidade.</p>

            <p>Organizada por Bruna Thamires, coordenadora Administrativa, Financeira e de Gestão de Pessoas, a
              ação foi bem avaliada pelos participantes, que destacaram o acolhimento das palestrantes e pediram
              mais encontros.</p>

            <div class="pull">
              <p>“Se uma única pessoa saiu dali decidida a marcar seus exames, a ação já valeu a pena.”</p>
              <span>Bruna Thamires · Coordenação Administrativa, Financeira e de Gestão de Pessoas</span>
            </div>

            <p>A proposta é dar mais espaço à conscientização no calendário de bem-estar da Juk. O Novembro Azul,
              voltado à saúde do homem, já está nos planos, e as sugestões recebidas no formulário de avaliação
              ajudarão a definir os temas do próximo ano.</p>""",
)

M["mapa"] = dict(
    arquivo="noticia-mapa-da-jornada.html", editoria="a-juk-ouviu", og="edicao-02.jpg",
    titulo="Mapa da jornada do cliente orienta melhorias na Assessoria Ativa",
    descricao="O Relacionamento mapeou a experiência dos clientes da Assessoria Ativa, do primeiro contato nas redes sociais à renovação ou saída: 50 pontos de contato e 21 oportunidades de melhoria.",
    corpo=f"""<p>O Relacionamento mapeou a experiência dos clientes da Assessoria Ativa, do primeiro contato nas
              redes sociais à renovação ou saída. São 50 pontos de contato em seis áreas: 37 visíveis ao
              assessorado e 13 nos bastidores. O documento identifica responsáveis, canais, prazos e dificuldades,
              com atenção às passagens entre equipes, quando informações sobre o cliente podem se perder.</p>

            <p>Liderado por Tatiana Cotrim, o trabalho contou com Janaína Amorim, da Controladoria, na extração de
              dados do EasyJur e reunião dos POPs, e teve acompanhamento de Eduardo Matzenbacher, diretor de
              Operações, e Gabriel Bellini, coordenador de Relações com o Mercado.</p>

            <p>Apresentado em outubro, o mapa apontou <b>21 oportunidades de melhoria. Nove viraram metas para o
              último trimestre do ano, e quatro já foram concluídas:</b></p>

            <div class="callout">
              <h4>Já concluídas</h4>
              <ul>
                <li><b>Saída organizada:</b> procedimento definido, com prazo total e passo a passo para o
                  cliente.</li>
                <li><b>Relatório ativo:</b> cobertura medida, alcançando quase todos os assessorados com processo
                  judicial a cada dois meses.</li>
                <li><b>Renovação com mais contexto:</b> Stephanie Molina, de Relações com o Mercado, passou a
                  receber pesquisas de satisfação e atualizações dos clientes ao longo do ano.</li>
                <li><b>Atenção ao baixo uso:</b> identificação dos assessorados que pouco utilizam a assessoria,
                  perfil com maior risco de não renovar, para acompanhamento próximo.</li>
              </ul>
            </div>

            <p>Até o fim do ano, o time prepara os POPs do Raio-X Trabalhista, do Pack LGPD e do Relatório Ativo
              dos Assessorados, para registrar as etapas dessas entregas e criar indicadores de controle.</p>""",
)

M["elogios"] = dict(
    arquivo="noticia-elogios-de-outubro.html", editoria="elogios", og="elogios-de-outubro.jpg",
    titulo="Elogios de outubro",
    descricao="Em outubro, os clientes registraram 57 elogios ao nosso time: 47 com nome e sobrenome e mais 10 para a Equipe Juk como um todo.",
    corpo=f"""{foto("ranking-elogios-outubro.webp", "Ranking individual de menções de outubro", "Pódio e ranking individual de menções em outubro.", classe="photo card", estilo="--ar: 2000 / 1414")}

            <p>Em outubro, os clientes registraram 57 elogios ao nosso time. Foram 47 com nome e sobrenome e mais
              10 para a Equipe Juk como um todo.</p>

            <p>No pódio, a advogada Gabriela Saling lidera com 10 menções, seguida pela Joanna Holthausen, com 8, e
              pela Rafaela Martins, com 6. Mas o gráfico mostra mais do que o pódio: são 16 pessoas lembradas pelo
              nome, em áreas diferentes do escritório. Cada menção é um cliente que parou para dizer que fez
              diferença.</p>

            <div class="callout">
              <h4>O pódio de outubro</h4>
              <ul>
                <li><b>1º · Gabriela Saling</b> — 10 menções</li>
                <li><b>2º · Joanna Holthausen</b> — 8 menções</li>
                <li><b>3º · Rafaela Martins</b> — 6 menções</li>
              </ul>
            </div>

            <p>Parabéns a todos. É no dia a dia de cada um que a gente luta pelos negócios mais valiosos e
              respeitados da harmonização.</p>""",
)

M["carta"] = dict(
    arquivo="noticia-esse-espaco-quer-o-seu-nome.html", editoria="voz-do-time", og="edicao-02.jpg",
    titulo="Esse espaço quer o seu nome",
    descricao="Não espere alguém perceber. Conte uma conquista sua, reconheça um colega, divida algo que aprendeu. Uma carta de Dani Sisnandes, editora do Zine Juk.",
    corpo=f"""            <p>Esse mês eu custei a começar a escrever o nosso jornal interno, e olha que essa é uma das partes do
              trabalho de que eu mais gosto, mas me desanimou ver tão poucas pautas chegando de um time que eu sei
              que tem tanto pra contar.</p>

            <p>Eu tenho uma hipótese, e ela é também uma confissão, porque é assim que eu me sinto: a gente passa o
              dia fazendo as coisas funcionarem, e quando chega a hora de compartilhar não vê necessidade, porque
              na nossa cabeça, só fizemos o nosso trabalho.</p>

            <p>É frustrante se dedicar a algo e sentir que passou batido. Só que o mais frustrante de tudo é
              perceber que, às vezes, passa batido até por nós mesmos.</p>

            <p>Foi pra dar espaço a essas histórias que o Zine nasceu. Pra contar da skill que salvou alguém do
              time de um B.O.zão, do atendimento que virou elogio, da vitória que abriu caminho pra outras pessoas
              vencerem também.</p>

            <div class="pull">
              <p>“Não espere alguém perceber, porque o mundo raramente funciona assim.”</p>
            </div>

            <p>Conte uma conquista sua, reconheça um colega, divida algo que aprendeu. A gente merece ter orgulho
              do que faz e falar sobre isso sem sentir que está se exibindo. E contar a história de alguém do time
              pode ser o primeiro passo pra gente reconhecer o próprio papel também.</p>

            <p>Por isso, na próxima edição, manda a sua pauta. Conta do seu jeito por aqui:
              <a href="{PAUTAS}" target="_blank" rel="noopener">jukcattani.com.br/pautas</a>.</p>

            <p>O Zine é nosso. E a gente quer muito colocar cada vez mais nomes nessas páginas.</p>

            <div class="assina-carta">
              <p style="margin:0 0 6px">Com carinho,</p>
              <b>Dani Sisnandes</b>
              <small>Coordenadora de Comunicação e Marketing da Juk e editora do Zine Juk</small>
            </div>""",
)

# ---------------------------------------------------------------- asides da edição
ASIDES = {
    "prova-de-bastidor": """          <div class="block">
            <h5>Como funciona o plantão</h5>
            <ul class="lista">
              <li><b>Segunda a sexta:</b> das 18h às 22h</li>
              <li><b>Sábados e domingos:</b> período integral</li>
              <li><b>Rodízio</b> entre o time do comercial</li>
              <li>Quem está de plantão atende, entende o caso e <b>já agenda a reunião</b></li>
            </ul>
          </div>
          <div class="block">
            <h5>Juk After em números</h5>
            <div class="stats">
              <div class="stat"><b>+1 mil</b><span>pessoas procuraram a Juk pelo WhatsApp entre janeiro e agosto</span></div>
              <div class="stat"><b>~3 mil</b><span>conversas do Digisac analisadas pelo marketing</span></div>
              <div class="stat"><b>2 + 1</b><span>assessorias e pacote de documentos vendidos em pouco mais de um mês</span></div>
            </div>
          </div>""",
    "collab": """          <div class="block">
            <h5>Quem fez</h5>
            <ul class="lista">
              <li><b>Relacionamento</b> — reestruturação das boas-vindas</li>
              <li><b>Marketing</b> — suporte na página e no material</li>
            </ul>
          </div>
          <div class="block">
            <h5>O que muda</h5>
            <ul class="lista">
              <li>Página de boas-vindas <b>logo após a venda</b></li>
              <li>Fluxo e agenda próprios até a reunião inicial</li>
              <li>Canal do Relacionamento conhecido <b>desde o primeiro dia</b></li>
            </ul>
          </div>""",
    "ai-tu-veio": """          <div class="block">
            <h5>Nesta editoria</h5>
            <ul class="lista">
              <li><b>Assessoria Ativa</b> — resumo do cliente antes do primeiro contato</li>
              <li><b>Relacionamento</b> — três skills no Claude para auditorias e relatórios</li>
            </ul>
          </div>
          <div class="block">
            <h5>O que o resumo traz</h5>
            <ul class="lista">
              <li>Quem são os profissionais da clínica</li>
              <li>Como ela está estruturada</li>
              <li>Quais desafios enfrenta</li>
              <li>O que cada núcleo deve priorizar</li>
              <li>Canal de contato e advogado responsável</li>
            </ul>
          </div>""",
    "movimento": """          <div class="block">
            <h5>O plano que fez o caixa respirar</h5>
            <ul class="lista">
              <li>Contratos revistos, com <b>cobrança por módulo</b></li>
              <li>Multa ajustada aos parâmetros do Judiciário</li>
              <li><b>Mutirão de cobrança</b> e acompanhamento semanal</li>
              <li>Sentenças procedentes e bloqueio de contas</li>
            </ul>
          </div>
          <div class="block">
            <h5>Outubro Rosa: sinais de atenção</h5>
            <ul class="lista">
              <li>Nódulos</li>
              <li>Alterações na pele</li>
              <li>Secreção</li>
              <li>Mudanças no formato</li>
            </ul>
          </div>""",
    "a-juk-ouviu": """          <div class="block">
            <h5>O mapa em números</h5>
            <div class="stats">
              <div class="stat"><b>50</b><span>pontos de contato em seis áreas</span></div>
              <div class="stat"><b>37</b><span>visíveis ao assessorado, e 13 nos bastidores</span></div>
              <div class="stat"><b>21</b><span>oportunidades de melhoria</span></div>
              <div class="stat"><b>9 → 4</b><span>viraram metas do trimestre, e quatro já foram concluídas</span></div>
            </div>
          </div>""",
    "elogios": """          <div class="block">
            <h5>Outubro em números</h5>
            <div class="stats">
              <div class="stat"><b>57</b><span>elogios registrados pelos clientes</span></div>
              <div class="stat"><b>47</b><span>com nome e sobrenome</span></div>
              <div class="stat"><b>10</b><span>para a Equipe Juk como um todo</span></div>
              <div class="stat"><b>16</b><span>pessoas lembradas pelo nome</span></div>
            </div>
          </div>""",
}

ANIVERSARIANTES = [
    ("TM", "thayse-mattei.webp", "Thayse Varmeling Mattei", "02/10", "Home",
     "Tem a leitura como refúgio e a academia como rotina, e leva essa mesma dedicação pra advocacia. Uma "
     "combinação rara de estudo, força e constância, dentro e fora do escritório."),
    ("TR", "theivison-rocha.webp", "Theivison Vieira Lopes Rocha", "08/10", "ATP",
     "Faz parte do time do ATP, cuidando à distância da vigilância sanitária dos clientes lá de Maceió. Entre "
     "uma série na academia e um pagode pra relaxar, ainda sobra energia pra ajudar todo mundo que precisa. É "
     "aquele tipo de pessoa que nunca deixa ninguém na mão quando bate a dúvida."),
    ("EM", "eduardo-matzenbacher.webp", "Eduardo Matzenbacher", "21/10", "Diretoria",
     "Nosso gestor de operações, que corre atrás de resultado com a mesma intensidade de quem sabe que "
     "Fórmula 1 se vence nos detalhes e não só na velocidade. É o cara que organiza os bastidores da Juk, e se "
     "dependermos dele, sempre cruzaremos a linha de chegada."),
]

# ordem das editorias na edição completa
ORDEM = [
    ("prova-de-bastidor", ["juk-after"]),
    ("collab", ["boas-vindas"]),
    ("ai-tu-veio", ["assessoria-ativa", "treinamento-claude"]),
    ("movimento", ["caixa", "denuncia", "outubro-rosa"]),
    ("a-juk-ouviu", ["mapa"]),
    ("elogios", ["elogios"]),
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
                <div><b>{nome}</b><span class="data">{data} · {area}</span></div>
              </div>
              <p>{texto}</p>
            </div>""")
    return f"""    <section class="editoria" id="aniversariantes">
{editoria_head("aniversariantes")}

      <div class="conteudo solo">
        <div>
          <p class="intro-aniv">Outubro foi intenso por vários motivos, e um dos melhores foi ver tanta gente
            querida completando mais um ano de vida com a gente. Os aniversariantes do mês são:</p>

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
        secoes.append(f"""    <section class="editoria" id="{eid}">
{editoria_head(eid)}

      <div class="conteudo">
        <div>
{artigos}
        </div>

        <aside>
{ASIDES[eid]}
        </aside>
      </div>
    </section>""")
    secoes.append(bloco_aniversariantes())
    secoes.append(f"""    <section class="editoria" id="voz-do-time">
{editoria_head("voz-do-time")}

      <div class="conteudo solo">
        <div>
{artigo("carta")}
        </div>
      </div>
    </section>""")

    sumario = [
        ("materia.html", "Por que alguém escolheria você?", "Voz do Time"),
        ("#prova-de-bastidor", "Juk After: porque o problema não espera o horário comercial", "Prova de Bastidor"),
        ("#collab", "Boas-vindas à Juk com nova cara", "Collab do Mês"),
        ("#ai-tu-veio", "Assessoria Ativa prepara o primeiro contato e treinamento de IA agiliza o Relacionamento", "Aí Tu Veio"),
        ("#movimento", "O caixa que voltou a respirar, a denúncia arquivada e o Outubro Rosa", "Movimento Juk"),
        ("#a-juk-ouviu", "Mapa da jornada do cliente orienta melhorias na Assessoria Ativa", "A Juk Ouviu"),
        ("#elogios", "Elogios de outubro: 57 registros e 16 pessoas lembradas pelo nome", "Elogios do Mês"),
        ("#aniversariantes", "Feliz aniversário pra quem faz a Juk ser a Juk", "Aniversariantes"),
        ("#voz-do-time", "Esse espaço quer o seu nome", "Carta da editora"),
    ]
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
    titulo = "Por que alguém escolheria você?"
    desc = ("Posicionamento é a resposta para uma pergunta que todo mundo enfrenta, mesmo sem perceber. No "
            "treinamento de outubro, Guilherme Cattani propôs ao time três perguntas para encontrar a sua.")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — {titulo}</title>
{og_meta(titulo + " Por Guilherme Cattani", desc, "materia.html", "por-que-alguem-escolheria-voce.jpg")}
{FONTS}
  <style>{CSS_MATERIA}  </style>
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
        <span>Por Guilherme Cattani</span>
        <span class="dot"></span>
        <span>Fundador</span>
        <span class="dot"></span>
        <span>{MES} de {ANO}</span>
        <span class="dot"></span>
        <span>4 min de leitura</span>
      </div>
    </div>

    <figure class="photo">
      <img src="imagens/treinamento-guilherme.webp" alt="Guilherme Cattani no treinamento de outubro sobre posicionamento"
        onerror="this.style.display='none'">
      <figcaption>Guilherme Cattani no treinamento de outubro, sobre posicionamento.</figcaption>
    </figure>

    <div class="body-grid">
      <article>
        <h2 id="posicionamento">Uma pergunta que todo mundo enfrenta</h2>
        <p class="first">Posicionamento é a resposta para uma pergunta que todo mundo enfrenta, mesmo sem
          perceber: por que alguém escolheria você? Um cliente, um chefe, uma empresa, uma plateia. Quem tem essa
          resposta clara é lembrado, é chamado e é valorizado.</p>

        <p>Escolhi esse tema para o treinamento de outubro porque a Juk Cattani existe por causa de
          posicionamento. Antes de ter gestão, processo ou estrutura, eu tinha uma bandeira fincada num lugar onde
          ninguém estava. Comecei com dois clientes e posts horríveis no Facebook, falando com um público que
          nenhum advogado procurava. Deu certo porque eu estava sozinho ali. Muito do que existe aqui hoje,
          inclusive o salário de quem está lendo este texto, nasceu daí.</p>

        <h2 id="comunicar">Repertório na gaveta não basta</h2>
        <p>A reputação construída do jeito tradicional leva 20, 30 anos de títulos, livros e aulas. Eu percorri
          parte desse caminho, e ele me deu repertório. Só que repertório sozinho fica guardado na gaveta. Fazer as
          pessoas perceberem o seu valor é outro trabalho, e para isso não conheço nada com melhor custo-benefício
          do que comunicar.</p>

        <p>Hoje as pessoas estão mais impacientes e mais sozinhas. Procuram grupos onde se sintam menos estranhas
          e ouvem quem vive uma realidade parecida com a delas. Por isso nunca foi tão difícil falar com todo
          mundo. Quem quer ser ouvido precisa escolher para quem fala.</p>

        <h2 id="tres-perguntas">As três perguntas</h2>
        <ul class="razoes">
          <li><b>Quem é você, de verdade?</b> Sem essa resposta, você acaba falando só o que os outros querem
            ouvir, e em algum momento a realidade cobra.</li>
          <li><b>Que problema você resolve?</b> Dinheiro vem de problema, e o cliente procura alguém que entenda o
            que ele está vivendo. Ninguém acorda pensando em contratar um civilista.</li>
          <li><b>O quanto você entende das tensões daquele grupo?</b> Eu quase não falo de lei. Falo do cenário
            que o profissional da estética vive, e é por isso que ele se reconhece no que eu digo.</li>
        </ul>

        <h2 id="jeito-de-falar">O jeito de falar</h2>
        <p>O desafio está no jeito de falar, que precisa ser simples e deixar perceber a profundidade que existe
          por trás. Um caso contado em termos técnicos vira aula. O mesmo caso contado como história vai parar na
          mesa do café. E é preciso repetir. Tenho quase 3 mil posts sobre quatro temas, porque a gente lembra dos
          outros por uma ou duas características, nunca por vinte.</p>

        <p>Fórmula pronta não existe. Fica mais fácil comunicar sobre o que você vive, estuda e gosta. E isso vale
          muito além do Instagram: é como você pede valorização, resolve um conflito, explica o que sente.</p>

        <div class="pull">
          <p>“Não conheço nada que mude tanto a vida de uma pessoa custando tão pouco. Custa tempo. O resto é de
            graça.”</p>
        </div>

        <p>Por isso quero que vocês se observem, se pesquisem e se comuniquem. Se eu quisesse um time quieto, não
          teria passado quase duas horas falando disso.</p>

        <div class="share-fim">
          <span>Compartilhar</span>
          <button class="share" type="button" data-url="{BASE_URL}materia.html" data-titulo="{titulo} Por Guilherme Cattani" title="Compartilhar esta matéria" aria-label="Compartilhar esta matéria">{SHARE_SVG}</button>
        </div>

        <div class="author">
          <span class="av">GC</span>
          <div>
            <b>Guilherme Cattani</b>
            <small>Fundador · Juk Cattani</small>
          </div>
        </div>
      </article>

      <aside>
        <div class="block">
          <h4>Nesta matéria</h4>
          <ul class="toc">
            <li><a href="#posicionamento">Uma pergunta que todo mundo enfrenta</a></li>
            <li><a href="#comunicar">Repertório na gaveta não basta</a></li>
            <li><a href="#tres-perguntas">As três perguntas</a></li>
            <li><a href="#jeito-de-falar">O jeito de falar</a></li>
          </ul>
        </div>

        <div class="block">
          <h4>Para levar com você</h4>
          <ul class="marcas">
            <li><b>Quem é você, de verdade?</b>Sem isso, você fala só o que os outros querem ouvir.</li>
            <li><b>Que problema você resolve?</b>Dinheiro vem de problema.</li>
            <li><b>Quais as tensões do seu grupo?</b>É por elas que as pessoas se reconhecem em você.</li>
          </ul>
        </div>

        <div class="block">
          <h4>Comece por aqui</h4>
          <div class="help">
            <b>Conte a sua história no Zine</b>
            Uma conquista, um aprendizado, um colega que merece reconhecimento. Mande pela
            <a href="{PAUTAS}" target="_blank" rel="noopener">página de pautas</a>.
          </div>
        </div>
      </aside>
    </div>

    <section class="also">
      <h4>Leia também</h4>
      <div class="cols">
        <article class="col">
          <div class="thumb" style="background-image:url('imagens/juk-after.webp'); background-position: center 35%"></div>
          <div class="kicker">Prova de Bastidor</div>
          <h3>Juk After: porque o problema não espera o horário comercial</h3>
          <p>O novo plantão de noites e fins de semana já gerou a venda de duas assessorias em pouco mais de um mês.</p>
          <a class="more" href="noticia-juk-after.html">Ler matéria</a>
        </article>

        <article class="col">
          <div class="thumb b" style="background-image:url('imagens/assessoria-ativa.webp'); background-position: center 52%"></div>
          <div class="kicker">Aí Tu Veio</div>
          <h3>Assessoria Ativa prepara advogados para o primeiro contato</h3>
          <p>A cada cliente novo, os núcleos recebem um resumo com perfil, cenário e pontos de atenção.</p>
          <a class="more" href="noticia-assessoria-ativa.html">Ler matéria</a>
        </article>

        <article class="col">
          <div class="thumb c" style="background-image:url('imagens/ranking-elogios-outubro.webp'); background-size: contain; background-repeat: no-repeat; background-position: center; background-color: #1d2639"></div>
          <div class="kicker">Elogios do Mês</div>
          <h3>Elogios de outubro</h3>
          <p>57 elogios registrados pelos clientes e 16 pessoas lembradas pelo nome.</p>
          <a class="more" href="noticia-elogios-de-outubro.html">Ler matéria</a>
        </article>
      </div>
    </section>

{cta()}

  </div>
{SCRIPT_SHARE}
</body>

</html>
"""


def pagina_capa():
    pessoas = "\n".join(
        f"""            <li><span class="av">{ini}<img src="imagens/pessoas/{img}" alt="" onerror="this.style.display='none'"></span>
              <div>{nome} <small>{data} · {area}</small></div>
            </li>""" for ini, img, nome, data, area, _ in ANIVERSARIANTES)

    def nota(kicker, titulo, href, texto):
        return f"""          <div class="note">
            <div class="kicker">{kicker}</div>
            <h4><a href="{href}">{titulo}</a></h4>
            <p>{texto}</p>
          </div>"""

    notas = "\n".join([
        nota("Movimento Juk", "Quando o caixa volta a respirar graças à Juk", "noticia-caixa-volta-a-respirar.html",
             "Contratos revistos, mutirão de cobrança e sentenças procedentes devolveram fôlego financeiro a um "
             "dos clientes mais importantes do escritório."),
        nota("Movimento Juk", "Outubro Rosa leva conversa sobre prevenção para dentro da Juk", "noticia-outubro-rosa.html",
             "Cerca de 40 colaboradores acompanharam a palestra das voluntárias da Rede Feminina de Combate ao "
             "Câncer de Balneário Camboriú."),
        nota("A Juk Ouviu", "Mapa da jornada do cliente orienta melhorias na Assessoria Ativa", "noticia-mapa-da-jornada.html",
             "50 pontos de contato mapeados e 21 oportunidades de melhoria. Nove viraram metas do trimestre, e "
             "quatro já foram concluídas."),
        nota("Collab do Mês", "Boas-vindas à Juk com nova cara", "noticia-boas-vindas.html",
             "Relacionamento e Marketing criaram uma página que orienta o novo assessorado logo após a venda, "
             "antes mesmo da reunião inicial."),
        nota("Aí Tu Veio", "Treinamento de IA agiliza rotina do Relacionamento", "noticia-treinamento-claude.html",
             "Depois do “Claude aplicado à advocacia”, o time criou três skills para auditorias e relatórios."),
        nota("Elogios do Mês", "57 elogios em outubro", "noticia-elogios-de-outubro.html",
             "Gabriela Saling lidera o pódio com 10 menções, seguida por Joanna Holthausen e Rafaela Martins. "
             "16 pessoas foram lembradas pelo nome."),
    ])

    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — {ED}</title>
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
          Cattani. Esta é a nossa segunda edição.</p>
      </div>
    </header>

{nav("capa")}

    <div class="grid">
      <main class="main">
        <div class="kicker">Voz do Time</div>
        <a class="lead-link" href="materia.html">
          <h2 class="lead-title">Por que alguém escolheria você?</h2>
        </a>
        <p class="standfirst">Posicionamento é a resposta para uma pergunta que todo mundo enfrenta, mesmo sem
          perceber. No treinamento de outubro, o fundador contou como a Juk nasceu de uma bandeira fincada onde ninguém
          estava e propôs ao time três perguntas para encontrar a sua.</p>
        <p class="byline">Por Guilherme Cattani, fundador · 4 min de leitura</p>

        <figure class="photo">
          <img src="imagens/treinamento-guilherme.webp" alt="Guilherme Cattani no treinamento de outubro" onerror="this.style.display='none'">
          <figcaption>Guilherme Cattani no treinamento de outubro, sobre posicionamento.</figcaption>
        </figure>

        <div class="hr"></div>

        <div class="cols">
          <article class="col">
            <a class="thumb" href="noticia-juk-after.html" style="background-image:url('imagens/juk-after.webp'); background-position: center 35%" aria-label="Juk After"></a>
            <div class="kicker">Prova de Bastidor</div>
            <h3>Juk After: o problema não espera o horário comercial</h3>
            <p>Plantão de noites e fins de semana atende o lead na hora em que ele chama. Em pouco mais de um mês,
              vieram duas assessorias e um pacote de documentos.</p>
            <a class="more" href="noticia-juk-after.html">Ler matéria</a>
          </article>

          <article class="col">
            <a class="thumb b" href="noticia-assessoria-ativa.html" style="background-image:url('imagens/assessoria-ativa.webp'); background-position: center 52%" aria-label="Assessoria Ativa"></a>
            <div class="kicker">Aí Tu Veio</div>
            <h3>Advogados chegam ao primeiro contato já sabendo com quem vão falar</h3>
            <p>A Assessoria Ativa, conduzida por Janaína Amorim, passou a enviar aos núcleos um resumo de cada
              cliente novo.</p>
            <a class="more" href="noticia-assessoria-ativa.html">Ler matéria</a>
          </article>

          <article class="col">
            <a class="thumb c" href="noticia-denuncia-arquivada.html" style="background-image:url('imagens/denuncia-arquivada.webp'); background-position: 68% 40%" aria-label="Denúncia arquivada"></a>
            <div class="kicker">Movimento Juk</div>
            <h3>Contrato bem-feito, denúncia arquivada</h3>
            <p>Uma cláusula escrita desde o início levou o CRO a acolher integralmente a defesa do Núcleo Home.</p>
            <a class="more" href="noticia-denuncia-arquivada.html">Ler matéria</a>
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
            <img src="imagens/jukween-podio.webp" alt="Pódio do 2º Jukween, concurso de fantasias da Juk" onerror="this.style.display='none'">
            <figcaption>Os vencedores do 2º Jukween.</figcaption>
          </figure>
          <p class="mural-texto">Numa disputa apertadíssima, os nossos Jukers fizeram jus à fama de competitivos.
            Organizado pela Administração, o 2º Jukween celebrou os aniversariantes do mês e trouxe leveza para o
            fim de outubro, com boas risadas no concurso de fantasias. <b>Rayane conquistou o 1º lugar</b>,
            seguida por <b>Monique, em 2º</b>, e <b>José, em 3º</b>. Parabéns ao trio e a todo mundo que caprichou
            na produção e entrou na brincadeira!</p>
        </div>

        <div class="block">
          <h4>Frase da edição</h4>
          <div class="quote">
            <p>“Não conheço nada que mude tanto a vida de uma pessoa custando tão pouco. Custa tempo. O resto é de
              graça.”</p>
            <div class="who">Guilherme Cattani · Fundador</div>
          </div>
        </div>

        <div class="block">
          <h4>Outubro em números</h4>
          <div class="stats">
            <div class="stat"><b>57</b><span>elogios de clientes</span></div>
            <div class="stat"><b>16</b><span>pessoas lembradas pelo nome</span></div>
            <div class="stat"><b>50</b><span>pontos de contato na jornada do cliente</span></div>
            <div class="stat"><b>~40</b><span>colaboradores na palestra do Outubro Rosa</span></div>
          </div>
        </div>

        <div class="block">
          <h4>Aniversariantes de outubro</h4>
          <ul class="people">
{pessoas}
          </ul>
        </div>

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

    <section class="cta">
      <div>
        <h5>Esse espaço quer o seu nome</h5>
        <p>“Não espere alguém perceber, porque o mundo raramente funciona assim.” Leia a
          <a href="noticia-esse-espaco-quer-o-seu-nome.html">carta da editora</a> e mande a sua pauta para a
          {PROX_ED} pela <a href="{PAUTAS}" target="_blank" rel="noopener">página de pautas</a>.</p>
      </div>
      <a class="btn" href="edicao.html">Ler a edição completa</a>
    </section>

    <footer>
      <span>{FOOTER_ED}</span>
      <span>Jornal interno da Juk Cattani</span>
    </footer>

  </div>
</body>

</html>
"""


def redirect_ed01(arquivo):
    """Página antiga da Edição #01 na raiz -> redireciona para o arquivo."""
    destino = f"edicoes/01/{arquivo}"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZINE JUK — Edição #01</title>
  <link rel="canonical" href="{BASE_URL}{destino}">
  <meta http-equiv="refresh" content="0; url={destino}">
  <script>location.replace('{destino}' + location.hash);</script>
</head>

<body>
  <p>Esta matéria faz parte da Edição #01. <a href="{destino}">Clique aqui se não for redirecionado.</a></p>
</body>

</html>
"""


def main():
    novas = {m["arquivo"] for m in M.values()}
    saida = {
        "index.html": pagina_capa(),
        "edicao.html": pagina_edicao(),
        "materia.html": pagina_materia(),
    }
    for k in M:
        saida[M[k]["arquivo"]] = pagina_noticia(k)
    # notícias da Edição #01 que ficaram na raiz viram redirecionamento
    for f in sorted(ARQ.glob("noticia-*.html")):
        if f.name not in novas:
            saida[f.name] = redirect_ed01(f.name)

    for nome, html in saida.items():
        (RAIZ / nome).write_text(html, encoding="utf-8", newline="\n")
        print("ok", nome)


if __name__ == "__main__":
    main()
