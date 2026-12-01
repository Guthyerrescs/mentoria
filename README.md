# Mentoria Médica — Dr. Guthyerres Carvalho

Site estático publicado em https://mentoria.drguthyerrescarvalho.com.br (Vercel, projeto `mentoria-mebc`, branch `main`).

## Como editar

As páginas (`index.html`, `curso-implantes-hormonais/index.html`, `404.html`), o `sitemap.xml`, o `robots.txt` e o `llms.txt` são gerados por `tools/build.py`. Edite o texto no script e gere de novo:

```bash
python3 tools/build.py .
```

Estilos ficam em `assets/css/site.css` e o JavaScript em `assets/js/site.js`. A pasta `tools/` e este arquivo não são publicados (`.vercelignore`).
