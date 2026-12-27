#!/usr/bin/env python3
"""Writes the reusable article page templates to templates/.

To publish a new article:
  1. Copy templates/article-template-fr.html to articles/<slug>.html and
     templates/article-template-en.html to en/articles/<slug>.html.
  2. Replace every {{PLACEHOLDER}} (title, date, authors, summary, body).
  3. If a public PDF exists, put it in assets/docs/ and point the PDF button to it;
     otherwise leave the button disabled.
  4. Add a card for the article on publications.html / en/publications.html
     (see the .pub-card markup in build.py) with the matching data-cat.
Run: python3 make_templates.py
"""
import os, re
import build

ROOT = os.path.dirname(os.path.abspath(__file__))

TEXT = {
 "fr": dict(title="{{TITRE}}", cat_label="{{RUBRIQUE}}", date="{{DATE}}", date_iso="{{DATE_ISO}}",
            authors="{{AUTEURS}}", summary="{{RESUME}}",
            body="<p>{{CONTENU_PARAGRAPHE_1}}</p>\n    <p>{{CONTENU_PARAGRAPHE_2}}</p>",
            read_pdf="Télécharger PDF", back="← Toutes les publications", by="Par",
            note="Modèle d’article — remplacer chaque champ {{…}} avant publication."),
 "en": dict(title="{{TITLE}}", cat_label="{{CATEGORY}}", date="{{DATE}}", date_iso="{{DATE_ISO}}",
            authors="{{AUTHORS}}", summary="{{SUMMARY}}",
            body="<p>{{BODY_PARAGRAPH_1}}</p>\n    <p>{{BODY_PARAGRAPH_2}}</p>",
            read_pdf="Download PDF", back="← All publications", by="By",
            note="Article template — replace every {{…}} field before publishing."),
}

def rebase(html):
    # templates/ sits one level below the site root, like en/.
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|#|data:|\.\./)", url):
            return m.group(0)
        return f'{attr}="../{url}"'
    return re.sub(r'\b(href|src)="([^"]+)"', fix, html)

def article(lang):
    x = TEXT[lang]
    pubs = build.href("publications", lang, lang)
    body = f'''<!-- {x["note"]} -->
<article class="article">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">{x["cat_label"]}</p>
    <h1>{x["title"]}</h1>
    <p class="article-meta"><time datetime="{x["date_iso"]}">{x["date"]}</time> · {x["by"]} {x["authors"]}</p>
  </div></section>
  <section class="section"><div class="wrap article-body">
    <p class="lead">{x["summary"]}</p>
    {x["body"]}
    <!-- Optional public PDF (only documents approved by GARDD-MALI):
    <p><a class="btn btn-primary" href="../assets/docs/FILE.pdf" download>{x["read_pdf"]}</a></p>
    -->
    <p class="article-back"><a href="{pubs}">{x["back"]}</a></p>
  </div></section>
</article>'''
    html = build.layout(lang, "publications", f'{x["title"]} · GARDD-MALI', x["summary"], body)
    html = html.replace('<meta name="robots"', '<meta name="robots"')  # no-op, keeps head intact
    return rebase(html)

def main():
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    for lang in ("fr", "en"):
        with open(os.path.join(ROOT, "templates", f"article-template-{lang}.html"), "w", encoding="utf-8") as f:
            f.write(article(lang))
    print("wrote templates")

if __name__ == "__main__":
    main()
