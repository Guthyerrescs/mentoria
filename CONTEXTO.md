# Contexto do projeto — site da Mentoria GC

Resumo para continuar o trabalho em outra sessão. Este arquivo não é publicado no site (`.vercelignore`). O repositório é público: não coloque aqui senhas, tokens nem valores comerciais.

## O que é

Site estático da **Mentoria GC**, a mentoria médica do Dr. Guthyerres Carvalho Santos (CRM-RJ 01070126), no ar em https://mentoria.drguthyerrescarvalho.com.br

- `/` — página da mentoria
- `/curso-implantes-hormonais/` — página do Curso de Implantes Hormonais
- `sitemap.xml`, `robots.txt` (robôs de IA liberados), `llms.txt`, `404.html`
- `google9946be5542f1532c.html` — verificação do Google Search Console. **Não remover.**

Substituiu um build React antigo, cujo conteúdo era invisível para buscadores. O objetivo do projeto é SEO e GEO (aparecer em buscadores e em respostas de IA).

## Como editar

As páginas HTML, o `sitemap.xml`, o `robots.txt`, o `llms.txt` e o `site.webmanifest` são **gerados** por `tools/build.py`. Não edite o HTML à mão: edite o texto no script e rode

```bash
python3 tools/build.py .
```

- Estilos: `assets/css/site.css` (blocos mais novos ficam no fim do arquivo e sobrescrevem os anteriores)
- JavaScript: `assets/js/site.js` (menu, animação de entrada, controle dos vídeos)
- Fontes locais: Fraunces (títulos) e Manrope (texto). Cores: azul-marinho `#1c183e` e dourado `#c9a77c`
- Imagens em WebP em `assets/img/`, vídeos MP4 em `assets/video/` (H.264 + AAC, 720p, com `faststart`)

## Como publicar

A hospedagem é a **Vercel**, projeto `mentoria-mebc`, time `guthyerrescs-projects`, produção a partir do branch `main`.

A integração Vercel ↔ GitHub está quebrada (o projeto aponta para uma versão antiga do repositório), então **o merge no `main` não publica sozinho**. Depois do merge é preciso disparar o deploy:

- pela API da Vercel (`POST /v13/deployments` com `gitSource` do GitHub, `ref: main`, `target: production`), usando um token da conta; ou
- pelo painel da Vercel, em Deployments; ou
- reconectando o repositório em Settings → Git, o que devolve a publicação automática.

O token usado até aqui ficou salvo no ambiente de nuvem da sessão anterior e não está disponível em outra máquina.

Fluxo adotado: commit no branch de trabalho → pull request → merge no `main` → deploy → conferir no ar.

## Decisões do dono do site

- O nome do programa é **Mentoria GC**. O título grande da home continua "Mentoria médica em emagrecimento e reposição hormonal", por causa da busca.
- **Preços não aparecem no site.**
- Não há página de política de privacidade, por decisão dele. O site não coleta dados; a inscrição vai para um formulário externo (SurveyMonkey).
- A mentoria dura 6 meses e tem dois formatos, **presencial e online**. A vivência presencial é na **Clínica QORA**, Barra da Tijuca. **Não existe mais unidade no Leblon.**
- Sem protocolos fechados. Aulas gravadas na Hotmart, com acesso às aulas da turma anterior. Grupo fechado de mentorados.
- Tema "hormônios anabólicos" é descrito como **uso terapêutico, com foco em TRT**.
- Evitar promessas de resultado clínico ou financeiro ("efeitos colaterais mínimos", retorno financeiro dos implantes).
- Harvard: usar "curso de educação médica continuada da Harvard Medical School", igual aos outros dois sites.
- Instagram correto: `@drguthyerrescs` (o antigo `guthyerrescs` mudou de nome).
- Bloco de diferenciais: ele escolheu o formato de **lista editorial** (linhas com número, título e texto), depois de rejeitar duas versões em cartões.
- Imagens de pacientes que aparecem nos vídeos foram confirmadas por ele como autorizadas.
- Ele costuma aprovar cada publicação. Pergunte antes de publicar o que ele não pediu explicitamente.

## Depoimentos na home

Treze médicos, nove com vídeo, mais um vídeo compilado em destaque (`depoimentos-mentorados.mp4`).

| Médico | Credencial exibida | Vídeo |
|---|---|---|
| Dra. Luanne Gerbassi | Dermatologista · pós-graduada em endocrinologia | não |
| Dra. Luana Marroni | Pós-graduada em endocrinologia · CRM-RJ 52127123-7 | sim |
| Dra. Mayara Farias | Pós-graduada em endocrinologia | não |
| Dra. Laila Rodrigues | Médica · CRM-MG 93553 · Manhuaçu | sim |
| Dr. Rodrigo Chambarelli | Pós-graduado em endocrinologia · CRM-RJ 52-0125177-5 | sim |
| Dra. Andreia Maia | Médica · CRM-RJ 1197088 · RQE 53474 | sim |
| Dra. Fabiane Jardim | Oftalmologista | não |
| Dra. Nauara | Cardiologista | sim |
| Dra. Thais Burity | Pós-graduada em endocrinologia · CRM-RJ 1087983 | sim |
| Dr. Ewerton Vignolli | Pós-graduado em endocrinologia · CRM-RJ 1305804 | sim |
| Dr. Vinícius Carvalho | Médico · CRM 47449 · Lajeado | sim |
| Dra. Natasha Dutra | Pós-graduada em endocrinologia · CRM 112282-7 | sim |
| Dra. Isabella Sepulveda | Pós-graduada em endocrinologia | não |

Os cards da Thais, do Ewerton, do Vinícius, da Laila e da Andreia não têm citação escrita, só uma linha descrevendo o vídeo.

## Outros sites dele, ligados a este

- https://drguthyerrescarvalho.com.br — site clínico pessoal (WordPress + Elementor)
- https://clinicaqora.com.br — site da clínica (WordPress + Elementor)

Os dois já têm links para a mentoria, com frases dizendo que ele também ensina médicos (home e `/curriculo/` do site pessoal; home do site da clínica). A página `/bio/` do site pessoal tem um botão "Mentoria para Médicos". Esses sites são cuidados em outras conversas; avise antes de mexer neles.

Os dados estruturados deste site usam o mesmo identificador de pessoa do site pessoal (`https://drguthyerrescarvalho.com.br/#medico`).

## Situação no Google

O subdomínio foi verificado no Search Console, e o dono enviou o sitemap e pediu a indexação. O site foi publicado em 1º de dezembro de 2026; a indexação estava em andamento.

## Em aberto

Dependem do dono do site:

- Conferir se a bio do Instagram e o Linktree apontam para o site novo.
- A ficha do Google (business.google.com) ainda usava o endereço antigo do Instagram.
- A página do curso de implantes não tem foto nem vídeo.
- Uma frase escrita para cada depoimento que hoje é só vídeo.
- O botão "Inscrever-se no curso" leva ao Linktree; falta um link direto de inscrição.
- Legenda com nomes na foto do grupo na Clínica QORA, se ele quiser.

Técnico:

- Reconectar a Vercel ao GitHub para a publicação voltar a ser automática.
- A correção dos vídeos no Safari do Mac (`preload="metadata"` e um reforço no `site.js`) não foi testada em Safari real; o dono relatou que voltou a funcionar.
