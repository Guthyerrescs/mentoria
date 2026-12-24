import json, os, sys, html

OUT = sys.argv[1]
BASE = "https://mentoria.drguthyerrescarvalho.com.br"
MAIN = "https://drguthyerrescarvalho.com.br/"
FORM = "https://pt.surveymonkey.com/r/R7CD6CV"
WA = "https://wa.me/5521990384471"
IG = "https://www.instagram.com/drguthyerrescs/"
LINKTREE = "https://linktr.ee/DrGuthyerrescarvalho"
MAP_BARRA = "https://www.google.com/maps/search/?api=1&query=Av.+Jo%C3%A3o+Cabral+de+Mello+Neto%2C+850%2C+Barra+da+Tijuca%2C+Rio+de+Janeiro"
MODIFIED = "2026-12-24"
EXT = 'target="_blank" rel="noopener"'

PERSON = {
    "@type": "Person",
    "@id": MAIN + "#medico",
    "name": "Guthyerres Carvalho Santos",
    "alternateName": "Dr. Guthyerres Carvalho",
    "honorificPrefix": "Dr.",
    "jobTitle": "Médico",
    "description": "Médico. Atua com emagrecimento, reposição hormonal, menopausa e lipedema. Mentor de médicos nessas áreas.",
    "url": MAIN,
    "image": BASE + "/assets/img/dr-guthyerres-carvalho-retrato-1320.webp",
    "identifier": {"@type": "PropertyValue", "propertyID": "CRM-RJ", "value": "01070126"},
    "knowsAbout": ["Emagrecimento", "Reposição hormonal", "Menopausa", "Lipedema", "Implantes hormonais", "Mentoria médica"],
    "knowsLanguage": "pt-BR",
    "sameAs": [IG, "https://clinicaqora.com.br/", BASE + "/"],
}
ORG = {
    "@type": "EducationalOrganization",
    "@id": BASE + "/#organizacao",
    "name": "Mentoria GC · Dr. Guthyerres Carvalho",
    "url": BASE + "/",
    "logo": BASE + "/assets/img/icon-512.png?v=2",
    "founder": {"@id": MAIN + "#medico"},
    "email": "guthyerrescarvalho@hotmail.com",
    "telephone": "+55-21-99038-4471",
    "sameAs": [IG],
    "address": {"@type": "PostalAddress", "streetAddress": "Av. João Cabral de Mello Neto, 850, bl 2, sl 323", "addressLocality": "Rio de Janeiro", "addressRegion": "RJ", "postalCode": "22775-057", "addressCountry": "BR"},
}
PLACES = [
    {"@type": "Place", "name": "Clínica QORA", "url": "https://clinicaqora.com.br/", "address": {"@type": "PostalAddress", "streetAddress": "Av. João Cabral de Mello Neto, 850, bl 2, sl 323", "addressLocality": "Rio de Janeiro", "addressRegion": "RJ", "postalCode": "22775-057", "addressCountry": "BR"}},
]
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Mentoria GC · Dr. Guthyerres Carvalho", "inLanguage": "pt-BR", "publisher": {"@id": BASE + "/#organizacao"}}


def faq_html(items):
    out = ['<div class="faq">']
    for q, a in items:
        out.append(f'<details><summary>{q}</summary><div>{a}</div></details>')
    out.append('</div>')
    return "\n".join(out)


def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def faq_ld(items, url):
    return {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in items]}


def head(title, desc, path, og_img, graph, preload_img=None):
    url = BASE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    pre = f'<link rel="preload" as="image" href="{preload_img[0]}" imagesrcset="{preload_img[1]}" imagesizes="{preload_img[2]}" fetchpriority="high">' if preload_img else ""
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Dr. Guthyerres Carvalho Santos">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#06003a">
<meta property="og:locale" content="pt_BR">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mentoria GC · Dr. Guthyerres Carvalho">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{og_img}?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}{og_img}?v=2">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/albert-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/assets/css/site.css">
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
'''


def header(home):
    p = "" if home else "/"
    return f'''<header class="site-header">
<div class="wrap">
<a class="brand" href="/" aria-label="Mentoria GC · Dr. Guthyerres Carvalho — início"><img src="/assets/img/logo-mentoria-gc.svg" width="458" height="60" alt="Mentoria GC"></a>
<button class="nav-toggle" aria-controls="nav" aria-expanded="false" aria-label="Abrir menu"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="Principal">
<a href="{p}#mentoria">A mentoria</a>
<a href="{p}#sobre">O mentor</a>
<a href="{p}#temas">Temas</a>
<a href="{p}#depoimentos">Depoimentos</a>
<a href="{p}#faq">Dúvidas</a>
<a class="btn" href="{FORM}" {EXT}>Inscrever-se</a>
</nav>
</div>
</header>
'''


LEGAL_HOME = """<span>© 2026 Dr. Guthyerres Carvalho. Todos os direitos reservados.</span>
<span>Conteúdo destinado a médicos. Não substitui consulta médica.</span>"""


def footer(legal=LEGAL_HOME):
    return f'''<footer class="site-footer">
<div class="wrap">
<div class="grid">
<div>
<img src="/assets/img/logo-mentoria-gc.svg" width="458" height="60" alt="Mentoria GC" loading="lazy">
<p>Mentoria médica em emagrecimento e terapia hormonal, com prática real em consultório e condutas embasadas em fisiologia e evidências.</p>
<p>Dr. Guthyerres Carvalho Santos · Médico · <span style="white-space:nowrap">CRM-RJ 01070126</span></p>
</div>
<div>
<h3>Navegação</h3>
<ul>
<li><a href="/#mentoria">Mentoria GC</a></li>
<li><a href="/#sobre">Sobre o Dr. Guthyerres</a></li>
<li><a href="/#temas">Temas abordados</a></li>
<li><a href="/#faq">Perguntas frequentes</a></li>
<li><a href="/politica-de-privacidade/">Política de privacidade</a></li>
<li><a href="{MAIN}">Sou paciente (site clínico)</a></li>
</ul>
</div>
<div>
<h3>Contato</h3>
<ul>
<li><a href="{WA}" {EXT}>WhatsApp: +55 21 99038-4471</a></li>
<li><a href="mailto:guthyerrescarvalho@hotmail.com">guthyerrescarvalho@hotmail.com</a></li>
<li><a href="{IG}" {EXT}>Instagram: @drguthyerrescs</a></li>
<li><address>Av. João Cabral de Mello Neto, 850<br>Barra da Tijuca, Rio de Janeiro – RJ<br>22775-057</address></li>
</ul>
</div>
</div>
<div class="legal">
{legal}
</div>
</div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- HOME
FAQ_HOME = [
    ("O que é a Mentoria GC?",
     "<p>A Mentoria GC é a mentoria médica do Dr. Guthyerres Carvalho. É um treinamento de 6 meses para médicos que querem atuar com segurança em emagrecimento e reposição hormonal. Pode ser feito no formato presencial ou online e combina aulas, discussão de casos reais e vivência em consultório, no Rio de Janeiro. O objetivo é que, ao final, o médico esteja confortável para conduzir com segurança os casos do dia a dia de consultório.</p>"),
    ("Para quem a mentoria é indicada?",
     "<p>Para médicos que estão começando na área de emagrecimento e reposição hormonal e querem ganhar segurança nas condutas, entregar resultados consistentes com embasamento científico, viver do próprio consultório e deixar os plantões.</p>"),
    ("Para quem a mentoria não é indicada?",
     "<p>Não é indicada para médicos que pretendem atender por planos de saúde ou a preços populares, que buscam protocolos prontos ou que colocam o faturamento acima do bem-estar do paciente.</p>"),
    ("Quanto tempo dura a mentoria?",
     "<p>A mentoria dura 6 meses, com aula ao vivo toda quinta, presencial no Rio ou pelo Zoom. As aulas ficam gravadas na Hotmart para rever durante todo o período, e quem entra já tem acesso às aulas da turma anterior.</p>"),
    ("A mentoria é presencial ou online?",
     "<p>Há os dois formatos. No presencial, além das aulas, o médico acompanha o Dr. Guthyerres no consultório uma vez a cada duas semanas, em datas reservadas desde o fechamento do contrato. No online, além das aulas, são discutidos os casos mais interessantes do consultório, e o médico pode agendar dias avulsos de acompanhamento presencial, pagos à parte.</p>"),
    ("Moro fora do Rio de Janeiro. Consigo fazer a mentoria?",
     "<p>Sim. Quem mora fora costuma escolher o formato online e encaixar dois ou três dias seguidos de consultório quando viaja para o Rio de Janeiro.</p>"),
    ("Onde acontece a prática em consultório?",
     "<p>Na Clínica QORA, na Barra da Tijuca, Rio de Janeiro (Av. João Cabral de Mello Neto, 850, bloco 2, sala 323).</p>"),
    ("Como funciona a prática clínica supervisionada?",
     "<p>O médico acompanha atendimentos reais lado a lado com o Dr. Guthyerres: apenas o mentorado, o paciente e o mentor. Ele vê as condutas, a história de cada paciente, como os tratamentos e os implantes são apresentados e como a clínica funciona como um todo. Todas as prescrições e condutas ficam abertas para discussão.</p>"),
    ("Quais temas são abordados?",
     "<p>Emagrecimento, hipogonadismo e reposição de testosterona (TRT), menopausa, lipedema, implantes hormonais absorvíveis e silásticos, sarcopenia, osteoporose, estratégias dietéticas para atletas e para pacientes com obesidade, fitoterapia e gestão de carreira, que inclui captação de pacientes, vendas, marketing, posicionamento digital e organização fiscal.</p>"),
    ("A mentoria segue protocolos prontos?",
     "<p>Não. O Dr. Guthyerres não trabalha com protocolos fechados. A proposta é ensinar o médico a raciocinar em cima de cada caso e mostrar como ele conduz aquela situação.</p>"),
    ("Existe suporte fora das aulas?",
     "<p>Sim. Há um grupo fechado com todos os mentorados ativos, onde são compartilhados casos e condutas. O médico pode tirar dúvidas ali, inclusive durante um atendimento, e recebe resposta do Dr. Guthyerres e dos outros mentorados.</p>"),
    ("A mentoria tem garantia?",
     "<p>Sim. Se você estiver acompanhando as aulas e não sentir que o conteúdo está sendo útil para o seu desenvolvimento profissional, tem direito a reembolso.</p>"),
    ("Como faço para me inscrever?",
     f'<p>A inscrição começa pelo <a href="{FORM}" {EXT}>formulário de candidatura</a>. Se preferir tirar dúvidas antes, é possível <a href="{WA}" {EXT}>agendar uma videochamada com a equipe pelo WhatsApp</a>.</p>'),
]

HERO_SRCSET = "/assets/img/dr-guthyerres-carvalho-retrato-480.webp 480w, /assets/img/dr-guthyerres-carvalho-retrato-880.webp 880w, /assets/img/dr-guthyerres-carvalho-retrato-1320.webp 1320w"
HERO_SIZES = "(max-width:900px) 360px, 440px"

home_title = "Mentoria GC: mentoria médica em emagrecimento e hormônios | Dr. Guthyerres Carvalho"
home_desc = "Mentoria de 6 meses para médicos, presencial ou online: aulas, casos reais e vivência em consultório no Rio de Janeiro. Emagrecimento, reposição hormonal, implantes e menopausa."

home_graph = [
    WEBSITE, ORG, PERSON,
    {"@type": "WebPage", "@id": BASE + "/#webpage", "url": BASE + "/", "name": home_title, "description": home_desc, "inLanguage": "pt-BR",
     "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#mentoria-medica"}, "dateModified": MODIFIED,
     "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + "/assets/img/og-mentoria.jpg", "width": 1200, "height": 630}},
    {"@type": "Course", "@id": BASE + "/#mentoria-medica", "name": "Mentoria GC", "alternateName": "Mentoria Médica em Emagrecimento e Reposição Hormonal",
     "description": "Treinamento de 6 meses para médicos, presencial ou online, com aula ao vivo toda quinta, discussão de casos reais e vivência em consultório, sobre emagrecimento, reposição de testosterona, menopausa, lipedema, implantes hormonais e gestão de carreira.",
     "url": BASE + "/", "inLanguage": "pt-BR", "provider": {"@id": BASE + "/#organizacao"},
     "educationalLevel": "Educação médica continuada",
     "audience": {"@type": "EducationalAudience", "educationalRole": "Médicos"},
     "teaches": ["Emagrecimento", "Hipogonadismo e reposição de testosterona", "Menopausa", "Lipedema", "Implantes hormonais absorvíveis e silásticos", "Sarcopenia", "Osteoporose", "Estratégias dietéticas para atletas e obesidade", "Fitoterapia", "Gestão de carreira e consultório médico"],
     "timeRequired": "P6M",
     "hasCourseInstance": [{"@type": "CourseInstance", "name": "Mentoria presencial", "courseMode": "Onsite", "instructor": {"@id": MAIN + "#medico"}, "location": PLACES, "courseWorkload": "P6M"}, {"@type": "CourseInstance", "name": "Mentoria online", "courseMode": "Online", "instructor": {"@id": MAIN + "#medico"}, "courseWorkload": "P6M"}]},
    {"@type": "VideoObject", "@id": BASE + "/#video-depoimentos", "name": "Depoimentos de médicos mentorados pelo Dr. Guthyerres Carvalho",
     "description": "Médicos que passaram pela Mentoria GC contam como foi a vivência em consultório, a prática com implantes hormonais e o que mudou na carreira.",
     "thumbnailUrl": BASE + "/assets/img/depoimentos-mentorados-poster.webp", "contentUrl": BASE + "/assets/video/depoimentos-mentorados.mp4",
     "uploadDate": "2026-10-27T00:00:00-03:00", "duration": "PT3M26S", "inLanguage": "pt-BR"},
    faq_ld(FAQ_HOME, BASE + "/"),
]

home_body = f'''<main id="conteudo">

<section class="hero">
<div class="wrap">
<div>
<p class="eyebrow">Mentoria GC · para médicos</p>
<h1>Mentoria médica em <em>emagrecimento</em> e <em>reposição hormonal</em></h1>
<p class="lead">Seis meses ao lado do Dr. Guthyerres Carvalho, no formato presencial ou online, com aulas, discussão de casos e vivência em consultório real, para você prescrever com segurança e entregar resultados consistentes, baseados nas melhores evidências.</p>
<div class="cta-row">
<a class="btn" href="{FORM}" {EXT}>Inscrever-se na mentoria</a>
<a class="btn ghost" href="{MAIN}">Sou paciente</a>
</div>
<p class="byline">Com <strong>Dr. Guthyerres Carvalho Santos · Médico · <span style="white-space:nowrap">CRM-RJ 01070126</span></strong></p>
</div>
<figure class="hero-figure">
<img src="/assets/img/dr-guthyerres-carvalho-retrato-880.webp" srcset="{HERO_SRCSET}" sizes="{HERO_SIZES}" width="880" height="1100" alt="Retrato do Dr. Guthyerres Carvalho, médico e mentor" fetchpriority="high">
<figcaption><b>6 meses</b>de aulas e vivência clínica em consultório real</figcaption>
</figure>
</div>
</section>

<div class="strip">
<div class="wrap">
<ul>
<li><b>6 meses</b>de acompanhamento direto com o mentor</li>
<li><b>Consultório real</b>só você, o paciente e o mentor</li>
<li><b>Presencial ou online</b>você escolhe o formato</li>
<li><b>Grupo de mentorados</b>casos e dúvidas respondidos no dia a dia</li>
</ul>
</div>
</div>

<section class="section white" id="resumo" aria-labelledby="h-resumo">
<div class="wrap split">
<div class="reveal">
<p class="kicker"><i>01</i> Em resumo</p>
<h2 id="h-resumo">O que é a <em>Mentoria GC</em></h2>
<p class="answer" style="margin-top:28px">A Mentoria GC é a mentoria médica do Dr. Guthyerres Carvalho: um treinamento de 6 meses para médicos que querem atuar com segurança em emagrecimento e reposição hormonal. Pode ser feita no formato presencial ou online e combina aulas, discussão de casos reais e vivência em consultório, no Rio de Janeiro.</p>
</div>
<dl class="facts reveal">
<div><dt>Para quem</dt><dd>Médicos começando em emagrecimento e reposição hormonal</dd></div>
<div><dt>Duração</dt><dd>6 meses</dd></div>
<div><dt>Formato</dt><dd>Presencial ou online, com aula ao vivo toda quinta, gravada para rever</dd></div>
<div><dt>Onde</dt><dd>Online e no consultório, no Rio de Janeiro</dd></div>
<div><dt>Mentor</dt><dd>Dr. Guthyerres Carvalho Santos, médico, <span style="white-space:nowrap">CRM-RJ 01070126</span></dd></div>
<div><dt>Temas</dt><dd>Emagrecimento, testosterona, menopausa, lipedema, implantes e gestão</dd></div>
<div><dt>Suporte</dt><dd>Grupo fechado com todos os mentorados ativos</dd></div>
<div><dt>Garantia</dt><dd>Reembolso se as aulas não forem úteis para você</dd></div>
</dl>
</div>
</section>

<section class="pull" aria-label="Proposta da mentoria">
<div class="wrap">
<blockquote class="reveal">Eu ajudo médicos que estão começando na área de emagrecimento e reposição hormonal a ganharem segurança nas suas condutas, entregarem resultados consistentes, fidelizando o paciente e aumentando seu faturamento.
<cite>Dr. Guthyerres Carvalho</cite></blockquote>
</div>
</section>

<section class="section" id="mentoria" aria-labelledby="h-mentoria">
<div class="wrap">
<div class="split">
<div class="reveal">
<p class="kicker"><i>02</i> Como funciona</p>
<h2 id="h-mentoria">Teoria avançada e <em>prática clínica real</em></h2>
</div>
<div class="prose reveal">
<p>A mentoria é um treinamento de 6 meses que cobre os principais temas do consultório do Dr. Guthyerres. O objetivo é que, ao final, você esteja confortável para fazer com segurança tudo o que ele faz no dia a dia de consultório.</p>
<p>Não há protocolos fechados. A proposta é ensinar você a raciocinar em cima de cada caso e mostrar como ele conduz aquela situação, sempre a partir da fisiologia e das evidências.</p>
<p>No consultório, você acompanha as condutas e a história de cada paciente e vê 100% do que é feito: como os tratamentos e os implantes são apresentados, como estão evoluindo os pacientes na prática, como são os orçamentos e como a clínica funciona e gera receita como um todo.</p>
<p>Toda quinta tem aula ao vivo. Quem quiser assiste presencialmente, no Rio, e quem está longe entra pelo Zoom. Ela fica gravada na Hotmart para você rever quando quiser ao longo dos 6 meses. Ao entrar, você já tem acesso a todas as aulas da turma anterior.</p>
<p class="note"><strong>Importante:</strong> esta mentoria não é indicada para médicos que pretendem atender a preços populares ou por planos de saúde. O foco é medicina de alta performance e resultados diferenciados.</p>
</div>
</div>

<div class="features reveal" style="margin-top:clamp(40px,6vw,72px)">
<article><span class="n">i.</span><h3>Prática real em consultório</h3><p>Você acompanha atendimentos reais lado a lado com o Dr. Guthyerres, com total privacidade (apenas você, o paciente e o mentor), observando a aplicação dos protocolos em casos complexos e variados. O objetivo é dar segurança para prescrever e precisão no manejo de terapias hormonais e implantes.</p></article>
<article><span class="n">ii.</span><h3>Aula ao vivo toda quinta</h3><p>O conteúdo é atualizado com as evidências científicas mais recentes e vai dos fundamentos fisiológicos às condutas do consultório. As aulas ficam gravadas na Hotmart durante os 6 meses, e você entra já com acesso às aulas da turma anterior.</p></article>
<article><span class="n">iii.</span><h3>Networking profissional</h3><p>A mentoria aproxima médicos interessados nas mesmas áreas de atuação. Essa rede costuma resultar em parcerias profissionais, troca de experiências e apoio que continua depois do fim do programa.</p></article>
<article><span class="n">iv.</span><h3>Grupo fechado de mentorados</h3><p>Um grupo com todos os mentorados ativos, onde são compartilhados casos e condutas. Se você estiver com um paciente na sua frente e tiver dúvida, pode perguntar ali: o Dr. Guthyerres responde e os outros médicos também dão a opinião deles.</p></article>
</div>

<div class="formats reveal" id="formatos">
<h3>Dois formatos, o mesmo conteúdo</h3>
<div class="places">
<article><h3>Presencial</h3><p>Além das aulas, você acompanha o Dr. Guthyerres no consultório uma vez a cada duas semanas. Esses dias ficam reservados para você desde o fechamento do contrato.</p>
<ul class="check"><li>Aula ao vivo toda quinta, no Rio ou pelo Zoom, gravada para rever</li><li>Consultório a cada duas semanas, com datas reservadas</li><li>Prática presencial da técnica de colocação de implantes</li><li>Grupo fechado de mentorados</li></ul>
<p class="fmt-note"><strong>Na prática:</strong> os médicos que vêm ao consultório sempre percebem a diferença que esses dias fazem, principalmente na técnica de colocação de implantes.</p></article>
<article><h3>Online</h3><p>Além das aulas, o Dr. Guthyerres separa os casos mais interessantes do consultório para discussão, principalmente os que fogem do comum e os que tiveram algum efeito fora do esperado.</p>
<ul class="check"><li>Aula ao vivo toda quinta, no Rio ou pelo Zoom, gravada para rever</li><li>Discussão de casos reais selecionados</li><li>Dias avulsos de consultório, pagos à parte</li><li>Grupo fechado de mentorados</li></ul>
<p class="fmt-note"><strong>Mora fora do Rio?</strong> A maioria escolhe o online e encaixa dois ou três dias seguidos de consultório quando viaja para a cidade para acompanhar o dia a dia do consultório e ver as consultas na prática.</p></article>
</div>
</div>

<div class="gallery reveal">
<figure><img src="/assets/img/mentoria-gc-turma-na-clinica-qora-1000.webp" srcset="/assets/img/mentoria-gc-turma-na-clinica-qora-560.webp 560w, /assets/img/mentoria-gc-turma-na-clinica-qora-1000.webp 1000w" sizes="(max-width:640px) 92vw, 560px" width="1000" height="1250" loading="lazy" alt="Dr. Guthyerres Carvalho com médicos mentorados na recepção da Clínica QORA"><figcaption>Dr. Guthyerres com mentorados na Clínica QORA.</figcaption></figure>
<figure><img src="/assets/img/mentoria-medica-encontro-presencial-e-online-1000.webp" srcset="/assets/img/mentoria-medica-encontro-presencial-e-online-560.webp 560w, /assets/img/mentoria-medica-encontro-presencial-e-online-1000.webp 1000w" sizes="(max-width:640px) 92vw, 560px" width="1000" height="1250" loading="lazy" alt="Encontro da mentoria médica com participantes na sala e por videochamada"><figcaption>Encontro da mentoria, com participantes na sala e por videochamada.</figcaption></figure>
</div>
</div>
</section>

<section class="section alt" id="para-quem" aria-labelledby="h-para-quem">
<div class="wrap">
<div class="section-head reveal">
<p class="kicker"><i>03</i> Para quem é</p>
<h2 id="h-para-quem">Essa mentoria é <em>para você?</em></h2>
</div>
<div class="fit reveal">
<div class="yes">
<h3>É para você se</h3>
<ul>
<li>Quer crescer na carreira</li>
<li>Quer se tornar referência na área</li>
<li>Quer entregar resultados consistentes, com segurança e embasamento científico</li>
<li>Quer viver do seu trabalho no consultório</li>
<li>Quer deixar de dar plantões</li>
</ul>
</div>
<div class="no">
<h3>Não é para você se</h3>
<ul>
<li>Deseja trabalhar com planos de saúde</li>
<li>Deseja atender por preços populares</li>
<li>Deseja seguir protocolos prontos</li>
<li>Coloca o faturamento acima do bem-estar do paciente</li>
</ul>
</div>
</div>
</div>
</section>

<section class="section white" id="sobre" aria-labelledby="h-sobre">
<div class="wrap split">
<figure class="about-figure reveal">
<img src="/assets/img/dr-guthyerres-carvalho-evento-medico-800.webp" srcset="/assets/img/dr-guthyerres-carvalho-evento-medico-480.webp 480w, /assets/img/dr-guthyerres-carvalho-evento-medico-800.webp 800w, /assets/img/dr-guthyerres-carvalho-evento-medico-1200.webp 1200w" sizes="(max-width:900px) 90vw, 520px" width="800" height="1067" loading="lazy" alt="Dr. Guthyerres Carvalho em curso sobre terapia com testosterona da Harvard Medical School">
<figcaption>Dr. Guthyerres em curso de atualização sobre terapia com testosterona, Harvard Medical School.</figcaption>
</figure>
<div class="prose reveal">
<p class="kicker"><i>04</i> O mentor</p>
<h2 id="h-sobre">Quem é o <em>Dr. Guthyerres Carvalho</em></h2>
<span class="cred">Médico · <span style="white-space:nowrap">CRM-RJ 01070126</span></span>
<p style="margin-top:24px">Dr. Guthyerres Carvalho Santos é médico e atua com emagrecimento, tratamento hormonal, menopausa e lipedema.</p>
<p>É reconhecido por uma abordagem ampla, que vai além dos sintomas e considera a história de vida e os aspectos metabólicos, emocionais e comportamentais de cada paciente. Mantém formação continuada, com participação em programas internacionais, incluindo curso de educação médica continuada da Harvard Medical School.</p>
<p>Hoje, cerca de 60% a 70% dos seus atendimentos são de mulheres na menopausa, e grande parte dos seus pacientes, homens e mulheres, usa implantes hormonais há bastante tempo. Com prática baseada em evidências, acompanha centenas de pacientes e recebe e treina médicos que desejam aprofundar seus conhecimentos em performance, hormônios e emagrecimento. Com suas estratégias de mentoria, já ajudou outros médicos a chegarem aos 100 mil de faturamento pela primeira vez.</p>
<ul class="chips" aria-label="Assuntos do consultório">
<li>Emagrecimento</li><li>Reposição hormonal</li><li>Lipedema</li><li>Menopausa</li><li>Qualidade de vida</li>
</ul>
<div class="cta-row"><a class="btn dark" href="{FORM}" {EXT}>Quero participar da mentoria</a></div>
</div>
</div>
</section>

<section class="section dark" id="temas" aria-labelledby="h-temas">
<div class="wrap">
<div class="section-head reveal">
<p class="kicker"><i>05</i> Conteúdo</p>
<h2 id="h-temas">Temas abordados <em>na mentoria</em></h2>
<p>A mentoria cobre os principais temas presentes no consultório do Dr. Guthyerres, sempre partindo da fisiologia e das melhores evidências para chegar à conduta.</p>
</div>
<div class="topics reveal">
<article><span class="n">01</span><h3>Emagrecimento</h3><p>Condução do paciente com excesso de peso, com estratégias personalizadas e baseadas em evidências para uma perda de peso saudável e sustentável.</p></article>
<article><span class="n">02</span><h3>Hipogonadismo e hormônios anabólicos</h3><p>Diagnóstico do hipogonadismo e uso terapêutico de hormônios anabólicos, com foco na reposição de testosterona (TRT): indicação, escolha da via, ajuste de dose e acompanhamento.</p></article>
<article><span class="n">03</span><h3>Menopausa</h3><p>Terapia hormonal na menopausa, com análise de casos reais, discussão de diagnósticos, condutas e resultados da prática clínica.</p></article>
<article><span class="n">04</span><h3>Implantes hormonais</h3><p>Implantes absorvíveis e silásticos: indicação, técnica de colocação e acompanhamento dos pacientes ao longo do tempo.</p></article>
<article><span class="n">05</span><h3>Lipedema</h3><p>Mecanismos hormonais e metabólicos envolvidos no lipedema e sua influência na composição corporal e no manejo clínico.</p></article>
<article><span class="n">06</span><h3>Sarcopenia e osteoporose</h3><p>Avaliação e tratamento da perda de massa muscular e de massa óssea, temas frequentes no paciente em terapia hormonal.</p></article>
<article><span class="n">07</span><h3>Estratégias dietéticas</h3><p>Abordagens nutricionais para dois perfis muito diferentes de consultório: atletas e pacientes com obesidade.</p></article>
<article><span class="n">08</span><h3>Fitoterapia</h3><p>Uso de fitoterápicos na prática clínica, com suas indicações e limites.</p></article>
<article><span class="n">09</span><h3>Gestão e carreira</h3><p>Captação de pacientes, vendas, marketing e posicionamento digital, além de organização PF/PJ e declaração de imposto.</p></article>
</div>
<div class="cta-row reveal"><a class="btn" href="{FORM}" {EXT}>Inscreva-se na mentoria</a></div>
</div>
</section>

<section class="section" id="depoimentos" aria-labelledby="h-depoimentos">
<div class="wrap">
<div class="section-head reveal">
<p class="kicker"><i>06</i> Depoimentos</p>
<h2 id="h-depoimentos">O que dizem os <em>médicos participantes</em></h2>
</div>
<div class="t-feature reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimentos-mentorados-poster.webp" width="720" height="1280" aria-label="Vídeo com depoimentos de médicos mentorados"><source src="/assets/video/depoimentos-mentorados.mp4" type="video/mp4"></video>
<div>
<p class="kicker">Vídeo · 3 min 26 s</p>
<h3>Os mentorados contam, com as próprias palavras</h3>
<p>Médicos que passaram pela mentoria falam sobre a vivência no consultório, a prática com implantes e o que mudou na rotina e na carreira depois do programa.</p>
<a class="btn" href="{FORM}" {EXT}>Quero participar da mentoria</a>
</div>
</div>
<div class="testimonials">
<div class="t-stack">
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-luanne-gerbassi-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo da Dra. Luanne Gerbassi"><source src="/assets/video/depoimento-dra-luanne-gerbassi.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Luanne Gerbassi</b><span>Dermatologista · pós-graduada em endocrinologia</span></div></div>
<blockquote>
<p>“Guthyerres conseguiu me fazer amar fisiologia, porque QUALQUER coisa que ele prescreve ele me mostra na fisiologia e não foi porque ‘falaram que deu certo’.”</p>
<p>“Não tenho o que falar, realmente foi um divisor pra mim e eu já via isso nas primeiras aulas (Graças a Deus por isso), posso falar por mim.”</p>
<p>“Hoje fica tudo muito claro pra mim, tanto do que fazer quanto do que não fazer, porque não teria sentido algum. Tudo clareia e você fica mais confiante do que está fazendo. É uma evolução, óbvio. Vivo tirando dúvidas com ele, mas hoje estou MUITO mais segura.”</p>
<details class="more"><summary>Ler depoimento completo</summary>
<p>“Me ensinou muito! Sua mentoria foi um divisor pra mim... como médica, como estudiosa e como crítica.”</p>
<p>“A real é que não consigo me imaginar sendo a médica que sou hoje, pensando como eu penso, se eu não tivesse a grande oportunidade de aprender com você. Se eu estava em cima do muro em relação aos implantes, hoje eu não estou mais. Valeu cada centavo, se pagou rápido.”</p>
<p>“E assim, já falei isso pra ele, mas acho que vale falar aqui também. Tô muito satisfeita em saber que meu dinheiro foi investido na pessoa certa (e meio que no escuro, porque me indicaram ele e apenas confiei rs).”</p>
<p>“Porque ao mesmo tempo que ele conversa comigo sobre faturamento, venda, ele não faz NADA passando por cima, enganando, ou enchendo linguiça pro paciente. Ele simplesmente faz porque ele acredita que vai dar resultado. E DÁ! Fideliza o paciente pelo resultado.”</p>
<p>“Se hoje ele fatura X, posso garantir que ele poderia estar faturando 5X, mas ele é honesto demais com o paciente pra isso e isso acalma meu coração.”</p>
<p>“Enfim... não estou puxando saco, só dando meu feedback aqui pra vocês como uma pessoa que decidiu investir dinheiro nisso e que tá valendo MUITO A PENA.”</p>
</details>
</blockquote>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-luana-marroni-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo da Dra. Luana Marroni"><source src="/assets/video/depoimento-dra-luana-marroni.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Luana Marroni</b><span>Pós-graduada em endocrinologia · CRM-RJ 52127123-7</span></div></div>
<blockquote>
<p>“Quando falo que a sua mentoria foi uma virada de chave é porque realmente foi. Melhor decisão que eu tomei.”</p>
<p>“Quando eu entrei na mentoria, eu falei que o meu sonho era dobrar o faturamento, que se você conseguisse me ajudar nisso até o final da mentoria eu estava muito feliz. Mais que tripliquei o faturamento. Surreal, nem eu acredito nesse crescimento tão rápido.”</p>
<p>“A Luanne me falou uma vez que a gente saía da mentoria pensando igual a você, e não é que acontece mesmo?! Vou renovar.”</p>
</blockquote>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-mayara-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo da Dra. Mayara Farias"><source src="/assets/video/depoimento-dra-mayara.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Mayara Farias</b><span>Pós-graduada em endocrinologia</span></div></div>
<blockquote>
<p>“Você me gestou no hormônio. Me ajudou a sair de 4 plantões. Me permitiu ter tempo com minha família.”</p>
<p>“Você e Juliana me tiraram de um burnout. Eu quebrei o pé e, se não fosse a mentoria, eu não iria nem pagar as minhas contas, porque não consegui fazer todos os plantões. Parece apelação de programa de TV, mas é real.”</p>
</blockquote>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-laila-poster.webp" width="360" height="640" aria-label="Depoimento em vídeo da Dra. Laila Rodrigues"><source src="/assets/video/depoimento-dra-laila.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Laila Rodrigues</b><span>Médica · CRM-MG 93553 · Manhuaçu</span></div></div>
<p class="t-note">De Manhuaçu (MG), procurava alguém que ensinasse “pegando na mão”. Depois de três dias de acompanhamento, diz que saiu com mais segurança para prescrever implantes.</p>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dr-rodrigo-chambarelli-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo do Dr. Rodrigo Chambarelli"><source src="/assets/video/depoimento-dr-rodrigo-chambarelli.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dr. Rodrigo Chambarelli</b><span>Pós-graduado em endocrinologia · CRM-RJ 52-0125177-5</span></div></div>
<blockquote>
<p>“Foi um verdadeiro divisor de águas.”</p>
<p>“Foi na mentoria que eu realmente evoluí. A prática faz toda diferença.”</p>
</blockquote>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-andreia-poster.webp" width="464" height="832" aria-label="Depoimento em vídeo da Dra. Andreia Maia"><source src="/assets/video/depoimento-dra-andreia.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Andreia Maia</b><span>Médica · CRM-RJ 1197088 · RQE 53474</span></div></div>
<p class="t-note">Depois de vários cursos de implantes e hormônios, sentia falta de alguém que a ajudasse na prática. Chegou por indicação de uma colega e conta que a mentoria trouxe segurança e embasamento. Já tinha consultório próprio e hoje está abrindo uma clínica bem maior.</p>
</div>
</article>
<article class="t-card reveal">
<div class="t-person"><span class="t-initials" aria-hidden="true">FJ</span><div><b>Dra. Fabiane Jardim</b><span>Oftalmologista</span></div></div>
<blockquote>
<p>“Amei o meu dia! Nem vi passar! Prometeu o básico e entregou o ‘mega multiplex’! Animada para o próximo!”</p>
</blockquote>
</article>
</div>
<div class="t-stack">
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-nauara-poster.webp" width="480" height="848" aria-label="Depoimento em vídeo da Dra. Nauara, cardiologista"><source src="/assets/video/depoimento-dra-nauara.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Nauara</b><span>Cardiologista</span></div></div>
<blockquote>
<p>“Eu já havia feito outros cursos, mas tinha muita dúvida, muita insegurança. Ele solucionou todas as minhas dúvidas, teve bastante prática.”</p>
<p>“Eu já terminei a mentoria dele atuando no meu consultório e implementando essa nova prática de implantes hormonais, o que mudou o perfil do meu consultório.”</p>
<details class="more"><summary>Ler depoimento completo</summary>
<p>“A minha experiência com o Guthyerres foi extremamente positiva. Eu fiz a mentoria dele sobre implantes hormonais.”</p>
<p>“Eu tenho hoje um faturamento acima de 100 mil e era uma meta de vida. Hoje eu já tenho até outras metas, então fiquei extremamente satisfeita em ter feito a mentoria do Guthyerres e essa parceria que dá tão certo. Então eu oriento todo mundo a confiar no Guthyerres, que tem uma metodologia excelente para ensinar e muita paciência.”</p>
</details>
</blockquote>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-thais-burity-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo da Dra. Thais Burity"><source src="/assets/video/depoimento-dra-thais-burity.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Thais Burity</b><span>Pós-graduada em endocrinologia · CRM-RJ 1087983</span></div></div>
<p class="t-note">Ela conta que já trabalhava com hormônios, mas com receio, e que acompanhar o tratamento no dia a dia, com evidência, trouxe segurança. Deixou o plantão para ficar só no consultório e destaca a rede de apoio entre os mentorados.</p>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dr-ewerton-vignolli-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo do Dr. Ewerton Vignolli"><source src="/assets/video/depoimento-dr-ewerton-vignolli.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dr. Ewerton Vignolli</b><span>Pós-graduado em endocrinologia · CRM-RJ 1305804</span></div></div>
<p class="t-note">Exausto de tantos plantões, buscava direcionamento sobre terapia, dose e quando começar ou não. Conta que em três meses deixou todos os plantões e hoje vive só do consultório, com foco em menopausa e terapia hormonal.</p>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dr-vinicius-carvalho-poster.webp" width="720" height="1280" aria-label="Depoimento em vídeo do Dr. Vinícius Carvalho"><source src="/assets/video/depoimento-dr-vinicius-carvalho.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dr. Vinícius Carvalho</b><span>Médico · CRM-RS 47449 · Lajeado</span></div></div>
<p class="t-note">Veio de Lajeado (RS) acompanhar o dia a dia do consultório no Rio de Janeiro. Diz que a mentoria esclareceu a parte hormonal, que não aprendeu na faculdade nem na pós, e que entregou mais do que ele esperava.</p>
</div>
</article>
<article class="t-card video reveal">
<video controls preload="metadata" playsinline poster="/assets/img/depoimento-dra-natasha-dutra-poster.webp" width="576" height="1024" aria-label="Depoimento em vídeo da Dra. Natasha Dutra"><source src="/assets/video/depoimento-dra-natasha-dutra.mp4" type="video/mp4"></video>
<div>
<div class="t-person"><div><b>Dra. Natasha Dutra</b><span>Pós-graduada em endocrinologia · CRM 112282-7</span></div></div>
<blockquote>
<p>“Eu tinha o conhecimento, mas faltava segurança para colocar aquilo em prática.”</p>
<p>“Quando eu comecei a mentoria, eu já sabia fazer implante, já sabia quais eram as indicações e entendia para que servia cada hormônio e como eles atuavam no corpo. Mas eu ainda não tinha segurança para, de fato, olhar para um paciente e falar: ‘É isso que esse paciente precisa. Essa é a quantidade que eu vou usar.’”</p>
<details class="more"><summary>Ler depoimento completo</summary>
<p>“Então, comecei a ir nas práticas e acompanhar os pacientes, ver as indicações, entender por que aquele implante tinha sido escolhido e, principalmente, ver esses pacientes retornando. Além disso, o Guthy compartilhava muitos casos no grupo dos mentorados, discutia indicação, mostrava os resultados... e tudo começou a fazer muito mais sentido na minha cabeça.”</p>
<p>“Foi realmente como se tivesse virado uma chave.”</p>
<p>“Hoje eu tenho muito mais segurança para indicar implantes e, mais do que isso, para trabalhar com hormônios de uma maneira geral. Recebo muitos pacientes que já usam hormônios, que querem usar ou que já usaram alguma coisa antes. E hoje eu consigo sentar e discutir isso com eles com segurança. Consigo falar: ‘Isso eu faço. Isso eu não faço.’ E, principalmente, consigo explicar o porquê.”</p>
<p>“Hoje eu sei o que estou fazendo e tenho segurança nas minhas decisões. Tanto que eu renovei a mentoria por mais seis meses. E, na prática, isso mudou muito o meu consultório. Eu indico a mentoria de olhos fechados!”</p>
</details>
</blockquote>
</div>
</article>
<article class="t-card reveal">
<div class="t-person"><img src="/assets/img/dra-isabella-sepulveda-240.webp" width="240" height="246" loading="lazy" alt="Dra. Isabella Sepulveda"><div><b>Dra. Isabella Sepulveda</b><span>Pós-graduada em endocrinologia</span></div></div>
<blockquote>
<p>“Desde que fiz a mentoria com o Guth, meu consultório evoluiu, minha carreira ganhou novos rumos e, mais do que isso, eu cresci como pessoa e como médica.”</p>
<p>“Conheço o Guth desde a escola e sempre admirei o quanto ele é estudioso, dedicado e comprometido com tudo o que faz. Quando me vi cheia de dúvidas em relação às terapias hormonais e aos implantes, sabia que precisava de alguém coerente, ético e com conhecimento de verdade, e imediatamente pensei nele.”</p>
<details class="more"><summary>Ler depoimento completo</summary>
<p>“Foi a melhor decisão que eu poderia ter tomado. Pude oferecer o melhor para minhas pacientes, com mais segurança, embasamento e propósito. Sou eternamente grata por essa troca e por essa amizade que vem de tantos anos e que hoje também se traduz em admiração profissional.”</p>
</details>
</blockquote>
</article>
</div>
</div>
<p class="disclaimer">Os depoimentos refletem a experiência pessoal de cada médico. Resultados clínicos e financeiros variam conforme a dedicação e o contexto de cada profissional.</p>
</div>
</section>

<section class="section tight white" id="garantia" aria-labelledby="h-garantia">
<div class="wrap">
<div class="section-head reveal">
<p class="kicker"><i>07</i> Garantia</p>
<h2 id="h-garantia">Garantia de <em>satisfação</em></h2>
</div>
<div class="guarantee one reveal">
<article><h3>Reembolso se não for útil para você</h3><p>Se você estiver acompanhando as aulas e não sentir que o conteúdo está sendo útil para o seu desenvolvimento profissional, tem direito a reembolso.</p></article>
</div>
<div class="cta-row reveal"><a class="btn dark" href="{FORM}" {EXT}>Quero participar da mentoria</a></div>
</div>
</section>

<section class="section" id="locais" aria-labelledby="h-locais">
<div class="wrap">
<div class="section-head reveal">
<p class="kicker"><i>08</i> Onde acontece</p>
<h2 id="h-locais">No Rio de Janeiro <em>e online</em></h2>
<p>A vivência em consultório acontece na <a href="https://clinicaqora.com.br/" target="_blank" rel="noopener">Clínica QORA</a>, na Barra da Tijuca. A aula de quinta é ao vivo, e você escolhe: presencialmente, no Rio, ou pelo Zoom.</p>
</div>
<div class="places reveal">
<article><h3>Clínica QORA · Barra da Tijuca</h3><address>Av. João Cabral de Mello Neto, 850, bloco 2, sala 323<br>Barra da Tijuca, Rio de Janeiro – RJ<br>CEP 22775-057</address><p class="place-links"><a class="link" href="{MAP_BARRA}" {EXT}>Ver no mapa</a><a class="link" href="https://clinicaqora.com.br/" {EXT}>Site da Clínica QORA</a></p></article>
<article><h3>Online</h3><address>Aula ao vivo toda quinta e discussões de caso por videochamada, de qualquer lugar do Brasil.<br>As aulas ficam gravadas para rever.</address><a class="link" href="#formatos">Ver os dois formatos</a></article>
</div>
<div class="callout reveal" id="contato">
<div><h3>Agende uma videochamada</h3><p>Quer tirar todas as dúvidas antes de se inscrever na mentoria? Agende uma videochamada com a equipe e entenda, de forma clara e personalizada, como funciona a metodologia.</p></div>
<a class="btn" href="{WA}" {EXT}>Agendar pelo WhatsApp</a>
</div>
</div>
</section>

<section class="section white" id="faq" aria-labelledby="h-faq">
<div class="wrap split">
<div class="reveal">
<p class="kicker"><i>09</i> Dúvidas</p>
<h2 id="h-faq">Perguntas <em>frequentes</em></h2>
<p style="margin-top:20px;color:var(--muted)">Não encontrou o que procurava? <a class="link" href="{WA}" {EXT}>Fale com a equipe</a></p>
</div>
<div class="reveal">
{faq_html(FAQ_HOME)}
</div>
</div>
</section>

<section class="final">
<div class="wrap">
<h2>Prescreva com segurança. <em>Viva do seu consultório.</em></h2>
<p>A inscrição começa pelo formulário de candidatura. A equipe entra em contato para os próximos passos.</p>
<div class="cta-row">
<a class="btn" href="{FORM}" {EXT}>Inscrever-se na mentoria</a>
<a class="btn ghost" href="{WA}" {EXT}>Tirar dúvidas no WhatsApp</a>
</div>
</div>
</section>

</main>
'''

nf_body = f'''<main id="conteudo">
<section class="final" style="min-height:70vh;display:grid;align-items:center">
<div class="wrap">
<h2>Página <em>não encontrada</em></h2>
<p>O endereço que você acessou não existe ou foi movido.</p>
<div class="cta-row"><a class="btn" href="/">Ir para a Mentoria GC</a><a class="btn ghost" href="/#faq">Perguntas frequentes</a></div>
</div>
</section>
</main>
'''


def write(path, content):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)



# ---------------------------------------------------------------- POLÍTICA DE PRIVACIDADE
# Texto fornecido pelo responsável. Não alterar a redação sem pedido dele.
P_PATH = "/politica-de-privacidade/"
pol_title = "Política de privacidade | Mentoria GC · Dr. Guthyerres Carvalho"
pol_desc = "Quais dados a Mentoria GC recebe, para que servem e como pedir para ver, corrigir ou apagar os seus, conforme a LGPD."
pol_graph = [
    WEBSITE, ORG,
    {"@type": "WebPage", "@id": BASE + P_PATH + "#webpage", "url": BASE + P_PATH, "name": pol_title, "description": pol_desc, "inLanguage": "pt-BR",
     "isPartOf": {"@id": BASE + "/#website"}, "dateModified": "2026-12-24"},
]
WA_POL = '<a href="https://wa.me/5521990384471" target="_blank" rel="noopener">https://wa.me/5521990384471</a>'
pol_body = f"""<main id="conteudo">

<section class="hero inner">
<div class="wrap">
<div>
<nav class="crumbs" aria-label="Trilha de navegação"><a href="/">Mentoria GC</a> &nbsp;/&nbsp; Política de privacidade</nav>
<h1>Política de <em>privacidade</em></h1>
<p class="byline">Última atualização: 24 de dezembro de 2026</p>
</div>
</div>
</section>

<section class="section white">
<div class="wrap policy prose">

<p>Esta página explica quais dados a Mentoria GC recebe, para que eles servem e como você pode pedir para ver, corrigir ou apagar os seus. Ela segue a Lei Geral de Proteção de Dados (LGPD, Lei nº 13.709/2018).</p>
<p>Vale para este site, para os formulários de inscrição da masterclass e da mentoria, inclusive os preenchidos no Instagram e no Facebook, e para o nosso atendimento no WhatsApp. O atendimento a pacientes não faz parte desta política.</p>

<h2>1. Quem é o responsável</h2>
<p>A responsável pelos dados é a GCS Instituto de Educação e Treinamento Ltda (GC Educação), CNPJ 31.173.821/0001-53, empresa do Dr. Guthyerres Carvalho Santos, médico, <span style="white-space:nowrap">CRM-RJ 01070126</span>. Endereço: Av. João Cabral de Mello Neto, 850, bloco 2, sala 323, Barra da Tijuca, Rio de Janeiro, RJ, CEP 22775-057.</p>
<p>Para qualquer assunto sobre seus dados, fale com a equipe pelo WhatsApp +55 21 99038-4471 ({WA_POL}).</p>

<h2>2. Quais dados recebemos</h2>
<ul>
<li>Inscrição na masterclass: nome, WhatsApp, e-mail (quando a inscrição é feita por este site), CRM com estado e se você já trabalha com implante hormonal.</li>
<li>Candidatura à mentoria: nome, e-mail, telefone e as demais respostas do formulário.</li>
<li>Atendimento e grupos: seu número, seu nome e as mensagens que você troca com a equipe ou envia nos grupos de WhatsApp da mentoria. Os outros participantes do grupo veem seu número, seu nome e sua foto.</li>
<li>Aulas ao vivo: nome usado na sala, horários de entrada e saída e a gravação da aula, com a imagem, a voz e as mensagens de quem participar.</li>
<li>Compra: os dados da compra e a situação do pagamento, informados pela Hotmart. Não recebemos o número do seu cartão.</li>
<li>Instagram e Facebook: interações com nossos perfis e anúncios, como assistir a um vídeo.</li>
</ul>
<p>Não envie dados que identifiquem pacientes nos formulários, nas mensagens ou nos grupos. Na discussão de casos, retire nome, rosto, documentos e qualquer outra informação que permita reconhecer a pessoa.</p>

<h2>3. Para que usamos</h2>
<ul>
<li>Fazer sua inscrição, enviar o link e os lembretes da masterclass. Base legal: seu consentimento, dado ao enviar o formulário.</li>
<li>Confirmar que você é médico. A masterclass e a mentoria são só para médicos, e podemos conferir o CRM na consulta pública dos conselhos. Base legal: legítimo interesse.</li>
<li>Responder à sua candidatura, matricular você e entregar as aulas. Base legal: contrato e etapas anteriores a ele.</li>
<li>Gravar as aulas ao vivo, para quem se inscreveu poder rever. A gravação fica disponível por tempo limitado. Base legal: legítimo interesse. Se não quiser aparecer, entre com a câmera e o microfone desligados.</li>
<li>Falar com você sobre a Mentoria GC e outras aulas para médicos. Base legal: consentimento ou legítimo interesse. Você pode pedir para parar a qualquer momento.</li>
<li>Escolher quem vê nossos anúncios e medir o resultado deles. Base legal: legítimo interesse. O item 4 explica como.</li>
<li>Cumprir obrigações fiscais e legais e nos defender em processos. Base legal: obrigação legal e exercício de direitos.</li>
</ul>

<h2>4. Anúncios no Instagram e no Facebook</h2>
<p>Podemos enviar à Meta telefones ou e-mails de inscritos, alunos, contatos da mentoria e médicos que participaram de cursos e grupos em que estivemos. Esses dados são codificados antes da comparação com as contas do Instagram e do Facebook. Isso serve para três coisas: mostrar anúncios a quem já nos conhece, deixar de mostrar a quem já é aluno e encontrar pessoas com perfil parecido.</p>
<p>Se não quiser que seu contato seja usado assim, avise pelo WhatsApp e nós o retiramos das listas. Você também pode mudar suas preferências de anúncios nas configurações do Instagram e do Facebook.</p>

<h2>5. Com quem compartilhamos</h2>
<p>Não vendemos seus dados. Eles passam pela nossa equipe e pelas empresas que usamos para trabalhar:</p>
<ul>
<li>Meta: anúncios, formulários no Instagram e no Facebook, e WhatsApp</li>
<li>SurveyMonkey: formulário de candidatura</li>
<li>Zoom: aulas ao vivo</li>
<li>Google: e-mails para quem pediu os próximos casos e convites da mentoria</li>
<li>Hotmart: pagamento e acesso às aulas</li>
<li>Vercel: hospedagem deste site</li>
<li>Windsor.ai e Claude, assistente de inteligência artificial da Anthropic: leitura do resultado dos anúncios e organização das listas de inscritos e de candidatos</li>
<li>Apple: cópia dos nossos arquivos de trabalho no iCloud</li>
</ul>
<p>Também podemos entregar dados a autoridades quando a lei exigir. Algumas dessas empresas guardam informações fora do Brasil. Nesses casos, a transferência segue as regras da LGPD, e cada empresa tem também a própria política de privacidade.</p>

<h2>6. Por quanto tempo guardamos</h2>
<ul>
<li>Inscritos e candidatos que não viraram alunos: até 24 meses depois do último contato.</li>
<li>Alunos: durante a mentoria e por até 5 anos depois, por causa de obrigações fiscais e legais.</li>
</ul>
<p>Se você pedir a exclusão antes, apagamos o que a lei não nos obrigar a manter.</p>

<h2>7. Seus direitos</h2>
<p>Você pode, sem custo:</p>
<ul>
<li>saber se temos dados seus e receber uma cópia;</li>
<li>corrigir o que estiver errado ou desatualizado;</li>
<li>pedir que seus dados sejam apagados, bloqueados ou anonimizados;</li>
<li>pedir a portabilidade dos dados;</li>
<li>saber com quem compartilhamos;</li>
<li>retirar o consentimento, ou não dar, e saber o que muda com isso;</li>
<li>se opor a um uso de que discorde.</li>
</ul>
<p>Faça o pedido pelo WhatsApp +55 21 99038-4471. Podemos pedir uma confirmação de identidade, para não entregar seus dados a outra pessoa. Respondemos em até 15 dias. Você também pode reclamar à Agência Nacional de Proteção de Dados (ANPD), em <a href="https://www.gov.br/anpd" target="_blank" rel="noopener">gov.br/anpd</a>.</p>

<h2>8. Cookies</h2>
<p>Este site não usa cookies de publicidade nem de medição de visitas. Os links para o formulário, o WhatsApp, o Instagram e a Hotmart levam a páginas de outras empresas, que podem usar cookies próprios. Se isso mudar neste site, esta página será atualizada antes. Na página de inscrição da aula, as suas respostas ficam guardadas no seu próprio navegador até você fechar a aba. Isso serve para o botão do grupo continuar na tela quando você volta do WhatsApp. Nós não recebemos essa cópia.</p>

<h2>9. Segurança</h2>
<p>O acesso aos dados fica restrito a quem precisa deles para trabalhar. Nenhum sistema é totalmente imune a falhas. Se houver um incidente com risco relevante para você, avisaremos você e a ANPD, como manda a lei.</p>

<h2>10. Mudanças nesta política</h2>
<p>Quando algo mudar, atualizamos esta página e a data no topo. Se a mudança for importante, avisamos também pelos nossos canais.</p>

</div>
</section>

</main>
"""
LEGAL_POL = "<span>© 2026 GCS Instituto de Educação e Treinamento Ltda · CNPJ 31.173.821/0001-53 · Dr. Guthyerres Carvalho Santos · Médico · <span style=\"white-space:nowrap\">CRM-RJ 01070126</span> · Conteúdo destinado a médicos.</span>"

write("index.html", head(home_title, home_desc, "/", "/assets/img/og-mentoria.jpg", home_graph,
                         ("/assets/img/dr-guthyerres-carvalho-retrato-880.webp", HERO_SRCSET, HERO_SIZES)) + header(True) + home_body + footer())
write("politica-de-privacidade/index.html", head(pol_title, pol_desc, P_PATH, "/assets/img/og-mentoria.jpg", pol_graph) + header(False) + pol_body + footer(LEGAL_POL))
write("404.html", head("Página não encontrada | Mentoria GC · Dr. Guthyerres Carvalho", "Página não encontrada.", "/404.html", "/assets/img/og-mentoria.jpg", [WEBSITE]).replace('content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"', 'content="noindex"') + header(False) + nf_body + footer())

write("robots.txt", f"""# Mentoria GC · Dr. Guthyerres Carvalho
User-agent: *
Allow: /

# Buscadores e assistentes de IA: acesso liberado
User-agent: GPTBot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: ClaudeBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: Bingbot
User-agent: CCBot
Allow: /

Sitemap: {BASE}/sitemap.xml
""")
write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{BASE}/</loc><lastmod>{MODIFIED}</lastmod></url>
  <url><loc>{BASE}{P_PATH}</loc><lastmod>2026-12-24</lastmod></url>
</urlset>
""")
write("site.webmanifest", json.dumps({
    "name": "Mentoria GC · Dr. Guthyerres Carvalho", "short_name": "Mentoria GC", "lang": "pt-BR", "start_url": "/", "display": "browser",
    "theme_color": "#06003a", "background_color": "#06003a",
    "icons": [{"src": "/assets/img/icon-192.png?v=2", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png?v=2", "sizes": "512x512", "type": "image/png"}]},
    ensure_ascii=False, indent=2) + "\n")

faq_md = "\n".join(f"### {strip_tags(q)}\n{strip_tags(a)}\n" for q, a in FAQ_HOME)
write("llms.txt", f"""# Mentoria GC · Dr. Guthyerres Carvalho

> A Mentoria GC é a mentoria médica do Dr. Guthyerres Carvalho: um treinamento de 6 meses para médicos que querem atuar com segurança em emagrecimento e reposição hormonal. Pode ser feito no formato presencial ou online e combina aula ao vivo toda quinta, discussão de casos reais e vivência em consultório, no Rio de Janeiro (Clínica QORA, Barra da Tijuca). Mentor: Dr. Guthyerres Carvalho Santos, médico, CRM-RJ 01070126.

## Fatos principais

- Público: médicos que estão começando em emagrecimento e reposição hormonal.
- Duração: 6 meses.
- Formatos: presencial (aulas mais acompanhamento no consultório uma vez a cada duas semanas, com datas reservadas) ou online (aulas mais discussão de casos selecionados, com dias avulsos de consultório pagos à parte).
- Aulas: ao vivo toda quinta, presencial no Rio ou pelo Zoom, e gravadas na Hotmart para rever durante os 6 meses; quem entra tem acesso às aulas da turma anterior.
- Método: sem protocolos fechados; o médico aprende a raciocinar em cima de cada caso.
- Temas: emagrecimento, hipogonadismo e reposição de testosterona (TRT), menopausa, lipedema, implantes hormonais absorvíveis e silásticos, sarcopenia, osteoporose, estratégias dietéticas para atletas e obesidade, fitoterapia e gestão de carreira (captação de pacientes, vendas, marketing, posicionamento digital, organização fiscal).
- Suporte: grupo fechado com todos os mentorados ativos, com casos e dúvidas respondidos pelo mentor.
- Garantia: reembolso se o participante estiver acompanhando as aulas e não sentir que estão sendo úteis.
- Não é indicada para: médicos que pretendem atender por planos de saúde ou a preços populares, ou que buscam protocolos prontos.
- Local: Clínica QORA, Av. João Cabral de Mello Neto, 850, bloco 2, sala 323, Barra da Tijuca, Rio de Janeiro, RJ, Brasil. Aula ao vivo toda quinta, presencial no Rio ou pelo Zoom.
- Inscrição: formulário de candidatura em {FORM}
- Contato: WhatsApp +55 21 99038-4471; guthyerrescarvalho@hotmail.com; Instagram @drguthyerrescs

## Páginas

- [Mentoria GC: mentoria médica em emagrecimento e reposição hormonal]({BASE}/): página principal, com funcionamento, temas, depoimentos, garantia e perguntas frequentes.

## Sobre o mentor

Dr. Guthyerres Carvalho Santos é médico e atua com emagrecimento, tratamento hormonal, menopausa e lipedema. Atende na Clínica QORA, no Rio de Janeiro. Site clínico para pacientes: {MAIN}

## Perguntas frequentes

{faq_md}""")
print("ok")
