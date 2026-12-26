#!/usr/bin/env python3
"""Generates the GARDD-MALI static bilingual site. Run from repo root."""
import os

BASE = "https://goodpagesstudio.github.io/gardd-mali/"
EMAIL = "registrygarddmali.youth@gmail.com"

PAIRS = [
    ("home", "index.html", "en/index.html"),
    ("about", "a-propos.html", "en/about.html"),
    ("programmes", "programmes.html", "en/programmes.html"),
    ("results", "resultats.html", "en/results.html"),
    ("publications", "publications.html", "en/publications.html"),
    ("partner", "partenariats.html", "en/partner.html"),
    ("contact", "contact.html", "en/contact.html"),
]
NAV = {
    "fr": [("home", "Accueil"), ("about", "À propos"), ("programmes", "Programmes"), ("results", "Résultats"),
           ("publications", "Publications"), ("partner", "Partenariats"), ("contact", "Contact")],
    "en": [("home", "Home"), ("about", "About"), ("programmes", "Programmes"), ("results", "Field Results"),
           ("publications", "Publications"), ("partner", "Partner With Us"), ("contact", "Contact")],
}
FILE = {k: {"fr": fr, "en": en} for k, fr, en in PAIRS}

def href(key, target_lang, from_lang):
    f = FILE[key][target_lang]
    if from_lang == "en":
        return "../" + f
    return f

def asset(path, lang):
    return ("../" if lang == "en" else "") + path

EMBLEM = '''<svg class="emblem" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><rect width="48" height="48" rx="13" fill="#1f4a33"/><circle cx="24" cy="17" r="7" fill="#c8913a"/><path d="M24 40V25" stroke="#f4efe4" stroke-width="2.2" stroke-linecap="round"/><path d="M24 31c-5 0-8-3-8.5-7.5 5 0 8 3 8.5 7.5z" fill="#9cc49a"/><path d="M24 27.5c4.5 0 7.5-2.8 8-7-4.5 0-7.5 2.8-8 7z" fill="#cfe3c6"/><path d="M9 40c5-2.5 10-2.5 15 0s10 2.5 15 0" stroke="#c8913a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'''

def icon(name):
    s = 'fill="none" stroke="#1f4a33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    P = {
      "agro": f'<path d="M12 21V11" {s}/><path d="M12 13c-4 0-6.5-2.5-7-6.5 4 0 6.5 2.5 7 6.5z" {s}/><path d="M12 10c3.5 0 6-2.3 6.5-6-3.5 0-6 2.3-6.5 6z" {s}/><path d="M4 21h16" {s}/>',
      "climate": f'<circle cx="12" cy="12" r="4" {s}/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" {s}/>',
      "bio": f'<path d="M5 19c0-8 5-13 14-14 0 9-5 14-14 14z" {s}/><path d="M5 19c3-4 6-7 10-9" {s}/>',
      "youth": f'<circle cx="9" cy="8" r="3" {s}/><circle cx="16.5" cy="9.5" r="2.4" {s}/><path d="M3.5 19c.5-3.5 2.7-5.5 5.5-5.5s5 2 5.5 5.5" {s}/><path d="M15 14.2c2.6 0 4.6 1.6 5.2 4.8" {s}/>',
      "resilience": f'<path d="M12 3l7.5 3v5.5c0 4.6-3.1 8-7.5 9.5-4.4-1.5-7.5-4.9-7.5-9.5V6z" {s}/><path d="M9 12l2.2 2.2L15.5 10" {s}/>',
      "sustain": f'<circle cx="12" cy="12" r="9" {s}/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z" {s}/>',
      "mail": f'<rect x="3" y="5" width="18" height="14" rx="2.5" {s}/><path d="M3.5 7l8.5 6 8.5-6" {s}/>',
      "phone": f'<path d="M5 4h3.5l1.8 4.5-2.2 1.4a11 11 0 0 0 5.9 5.9l1.4-2.2L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A15.5 15.5 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z" {s}/>',
      "pin": f'<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z" {s}/><circle cx="12" cy="10" r="2.4" {s}/>',
      "photo": f'<rect x="3" y="5" width="18" height="14" rx="2.5" {s}/><circle cx="9" cy="10" r="1.8" {s}/><path d="M4 17l5-4.5 4 3.5 3-2.5 4 3.5" {s}/>',
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{P[name]}</svg>'

SOCIAL_ICONS = {
 "LinkedIn": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0a66c2" d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z"/></svg>',
 "Facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#1877f2" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.7 4.53-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>',
 "X": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#111" d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.66l-5.21-6.82-5.97 6.82H1.67l7.73-8.84L1.25 2.25h6.83l4.71 6.23zm-1.16 17.52h1.83L7.08 4.13H5.12z"/></svg>',
 "Instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5.5" fill="none" stroke="#c13584" stroke-width="2"/><circle cx="12" cy="12" r="4.3" fill="none" stroke="#c13584" stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3" fill="#c13584"/></svg>',
 "TikTok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#111" d="M16.6 2h-3.2v13.4a2.6 2.6 0 1 1-2.6-2.6c.27 0 .53.04.77.12V9.6a5.8 5.8 0 1 0 5.03 5.75V8.9a6.7 6.7 0 0 0 3.9 1.25V6.95A3.95 3.95 0 0 1 16.6 2z"/></svg>',
 "YouTube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#ff0000" d="M23.5 6.2a3 3 0 0 0-2.12-2.13C19.5 3.55 12 3.55 12 3.55s-7.5 0-9.38.52A3 3 0 0 0 .5 6.2 31.4 31.4 0 0 0 0 12a31.4 31.4 0 0 0 .5 5.8 3 3 0 0 0 2.12 2.13c1.88.52 9.38.52 9.38.52s7.5 0 9.38-.52a3 3 0 0 0 2.12-2.13A31.4 31.4 0 0 0 24 12a31.4 31.4 0 0 0-.5-5.8z"/><path fill="#fff" d="M9.6 15.6V8.4l6.2 3.6z"/></svg>',
}
SOCIALS = [
 ("LinkedIn", "https://www.linkedin.com/in/gardd-mali-95461040a"),
 ("Facebook", "https://www.facebook.com/share/1A8RU5URP3/"),
 ("X", "https://x.com/garddmali"),
 ("Instagram", "https://www.instagram.com/gardd.mali"),
 ("TikTok", "https://www.tiktok.com/@gardd.mali"),
 ("YouTube", "https://youtube.com/@garddmali2021"),
]

def socials_html():
    items = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{SOCIAL_ICONS[n]}<span>{n}</span></a></li>' for n, u in SOCIALS)
    return f'<ul class="socials">{items}</ul>'

LANDSCAPE = '''<svg viewBox="0 0 520 560" role="img" aria-label="{alt}" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e3bf"/><stop offset="1" stop-color="#efc98f"/></linearGradient>
<clipPath id="c"><rect width="520" height="560" rx="28"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="520" height="560" fill="url(#sky)"/>
<circle cx="360" cy="170" r="78" fill="#d98a3c"/>
<circle cx="360" cy="170" r="104" fill="none" stroke="#d98a3c" stroke-opacity=".35" stroke-width="2"/>
<circle cx="360" cy="170" r="130" fill="none" stroke="#d98a3c" stroke-opacity=".2" stroke-width="2"/>
<g fill="#a8502f" opacity=".55"><circle cx="70" cy="70" r="3"/><circle cx="90" cy="70" r="3"/><circle cx="110" cy="70" r="3"/><circle cx="70" cy="90" r="3"/><circle cx="90" cy="90" r="3"/><circle cx="110" cy="90" r="3"/><circle cx="80" cy="110" r="3"/><circle cx="100" cy="110" r="3"/></g>
<path d="M0 330c80-40 150-30 230-8s190 10 290-30v268H0z" fill="#c8913a"/>
<path d="M0 380c110-30 200-10 290 8s160 0 230-18v190H0z" fill="#b5762f"/>
<path d="M0 440c120-26 230 4 320 10s140-10 200-20v130H0z" fill="#2f6a48"/>
<path d="M0 500c140-20 260 8 340 10s130-8 180-14v64H0z" fill="#1f4a33"/>
<g stroke="#f3e3c4" stroke-opacity=".55" stroke-width="2" fill="none"><path d="M0 462c120-22 230 4 320 10s140-8 200-18"/><path d="M0 482c120-22 230 4 320 10s140-8 200-18"/></g>
<g><path d="M128 420v-92" stroke="#3b2a1c" stroke-width="7" stroke-linecap="round"/><path d="M128 350l-34-26M128 344l30-30" stroke="#3b2a1c" stroke-width="5" stroke-linecap="round"/><ellipse cx="126" cy="312" rx="78" ry="16" fill="#1f4a33"/><ellipse cx="100" cy="300" rx="40" ry="11" fill="#2f6a48"/></g>
<g fill="#cfe3c6" opacity=".8">{millet}</g>
</g></svg>'''
millet = "".join(f'<path d="M{x} 520c-3-10 0-18 3-24 3 6 6 14 3 24z"/>' for x in range(30, 520, 34)) + "".join(f'<path d="M{x} 546c-3-9 0-16 3-21 3 5 6 12 3 21z"/>' for x in range(14, 520, 34))
LANDSCAPE = LANDSCAPE.replace("{millet}", millet)

PATTERN = '''<svg class="pattern" viewBox="0 0 300 300" aria-hidden="true" focusable="false"><g fill="none" stroke="#f3e3c4" stroke-width="2">{rings}</g><g fill="none" stroke="#c8913a" stroke-width="2">{dots}</g></svg>'''
PATTERN = PATTERN.replace("{rings}", "".join(f'<circle cx="150" cy="150" r="{r}"/>' for r in range(20, 150, 22)))
PATTERN = PATTERN.replace("{dots}", "".join(f'<path d="M{x} {y}l6 6-6 6-6-6z"/>' for x in range(20, 300, 40) for y in range(20, 300, 40)))

MARK = '''<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="31" fill="none" stroke="#c8913a" stroke-width="2"/><path d="M32 50V26" stroke="#f4efe4" stroke-width="2.5" stroke-linecap="round"/><path d="M32 38c-7 0-11-4-12-10 7 0 11 4 12 10z" fill="#9cc49a"/><path d="M32 33c6 0 10-3.6 10.8-9.4C36.6 23.6 32.6 27.2 32 33z" fill="#cfe3c6"/><circle cx="32" cy="20" r="5" fill="#c8913a"/></svg>'''

T = {
 "fr": dict(skip="Aller au contenu", menu="Menu", nav_label="Navigation principale", lang_label="Langue",
            brand_sub="Développement durable · Mali",
            foot_about="Groupe Action Recherche pour le Développement Durable au Mali, organisation de la société civile à but non lucratif.",
            foot_links="Pages", foot_contact="Contact", follow="Suivez-nous",
            credit='Site réalisé par <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", location="Mali",
            subj_partner="Partenariat%20avec%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI"),
 "en": dict(skip="Skip to content", menu="Menu", nav_label="Main navigation", lang_label="Language",
            brand_sub="Sustainable development · Mali",
            foot_about="Groupe Action Recherche pour le Développement Durable au Mali, a non-profit civil society organization.",
            foot_links="Pages", foot_contact="Contact", follow="Follow us",
            credit='Site by <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", location="Mali",
            subj_partner="Partnership%20with%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI"),
}

def layout(lang, key, title, desc, body):
    t = T[lang]
    fr_file, en_file = FILE[key]["fr"], FILE[key]["en"]
    cur_file = FILE[key][lang]
    nav = "".join(
        f'<li><a href="{href(k, lang, lang)}"{" aria-current=\"page\"" if k == key else ""}>{label}</a></li>'
        for k, label in NAV[lang])
    def langitem(code):
        if code == lang:
            return f'<span aria-current="true" lang="{code}">{code.upper()}</span>'
        label = "English" if code == "en" else "Français"
        return f'<a href="{href(key, code, lang)}" lang="{code}" hreflang="{code}" aria-label="{label}">{code.upper()}</a>'
    switch = f'<div class="lang" role="group" aria-label="{t["lang_label"]}">{langitem("fr")}<span class="sep" aria-hidden="true">|</span>{langitem("en")}</div>'
    home = href("home", lang, lang)
    foot_links = "".join(f'<li><a href="{href(k, lang, lang)}">{label}</a></li>' for k, label in NAV[lang])
    og_locale = "fr_FR" if lang == "fr" else "en_US"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1f4a33">
<link rel="canonical" href="{BASE}{cur_file}">
<link rel="alternate" hreflang="fr" href="{BASE}{fr_file}">
<link rel="alternate" hreflang="en" href="{BASE}{en_file}">
<link rel="alternate" hreflang="x-default" href="{BASE}{fr_file}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{og_locale}">
<meta property="og:url" content="{BASE}{cur_file}">
<link rel="icon" href="{asset("assets/favicon.svg", lang)}" type="image/svg+xml">
<link rel="preload" href="{asset("assets/fonts/fraunces.ttf", lang)}" as="font" type="font/ttf" crossorigin>
<link rel="preload" href="{asset("assets/fonts/inter.ttf", lang)}" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="{asset("style.css", lang)}">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{home}" aria-label="GARDD-MALI">{EMBLEM}<span class="brand-text"><span class="brand-name">GARDD-MALI</span><span class="brand-sub">{t["brand_sub"]}</span></span></a>
    {switch}
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"><i></i></span><span>{t["menu"]}</span></button>
    <nav class="nav" id="site-nav" aria-label="{t["nav_label"]}"><ul>{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="brand" href="{home}">{EMBLEM}<span class="brand-text"><span class="brand-name">GARDD-MALI</span><span class="brand-sub">{t["brand_sub"]}</span></span></a>
      <p>{t["foot_about"]}</p>
      <p style="margin-bottom:.2rem;font-weight:600;color:#fbf7ee">{t["follow"]}</p>
      {socials_html()}
    </div>
    <div>
      <h2>{t["foot_links"]}</h2>
      <ul>{foot_links}</ul>
    </div>
    <div>
      <h2>{t["foot_contact"]}</h2>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></li>
        <li><a href="tel:+22375830310">+223 75 83 03 10</a></li>
        <li><a href="tel:+22370583654">+223 70 58 36 54</a></li>
        <li>{t["location"]}</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom"><span>{t["rights"]}</span><span>{t["credit"]}</span></div>
</footer>
<script>
(function(){{
  var btn=document.querySelector('.menu-btn'), nav=document.getElementById('site-nav');
  if(!btn||!nav) return;
  function set(open){{ btn.setAttribute('aria-expanded', open?'true':'false'); nav.classList.toggle('is-open', open); }}
  btn.addEventListener('click', function(){{ set(btn.getAttribute('aria-expanded')!=='true'); }});
  document.addEventListener('keydown', function(e){{ if(e.key==='Escape' && btn.getAttribute('aria-expanded')==='true'){{ set(false); btn.focus(); }} }});
  document.addEventListener('click', function(e){{ if(!nav.contains(e.target) && !btn.contains(e.target)) set(false); }});
  window.addEventListener('resize', function(){{ if(window.innerWidth>1080) set(false); }});
}})();
</script>
</body>
</html>
'''

FOCUS = [
 ("agro", "agroecologie", "Agroécologie", "Agroecology",
  "Promouvoir des pratiques agricoles qui prennent soin des sols, de l’eau et des savoirs paysans, pour une production durable.",
  "Promoting farming practices that care for soils, water and farmers’ knowledge, for sustainable production."),
 ("climate", "action-climatique", "Action climatique", "Climate action",
  "Contribuer à l’atténuation des effets du changement climatique et à l’adaptation des communautés face à ses impacts.",
  "Contributing to mitigating climate change and helping communities adapt to its impacts."),
 ("bio", "biodiversite", "Restauration de la biodiversité", "Biodiversity restoration",
  "Œuvrer à la restauration des écosystèmes et à la protection de la diversité du vivant.",
  "Working to restore ecosystems and protect the diversity of living things."),
 ("youth", "jeunesse", "Engagement des jeunes", "Youth engagement",
  "Mobiliser et accompagner les jeunes comme acteurs du développement durable.",
  "Mobilising and supporting young people as actors of sustainable development."),
 ("resilience", "resilience", "Résilience communautaire", "Community resilience",
  "Renforcer la capacité des communautés à faire face aux chocs et à construire leur avenir.",
  "Strengthening communities’ ability to withstand shocks and build their future."),
 ("sustain", "developpement-durable", "Développement durable", "Sustainable development",
  "Relier recherche et action pour un développement qui répond aux besoins d’aujourd’hui sans compromettre ceux de demain.",
  "Linking research and action for development that meets today’s needs without compromising those of tomorrow."),
]

def L(lang, fr, en):
    return fr if lang == "fr" else en

def focus_cards(lang):
    out = []
    for i, (ic, anchor, fr, en, dfr, den) in enumerate(FOCUS, 1):
        out.append(f'''<article class="card"><span class="num" aria-hidden="true">0{i}</span><div class="icon">{icon(ic)}</div><h3><a href="{href("programmes", lang, lang)}#{anchor}">{L(lang, fr, en)}</a></h3><p>{L(lang, dfr, den)}</p></article>''')
    return '<div class="cards">' + "".join(out) + "</div>"

def cta_band(lang):
    t = T[lang]
    h = L(lang, "Construisons ensemble des partenariats durables", "Let’s build lasting partnerships together")
    p = L(lang, "Bailleurs, ONG et partenaires techniques : échangeons sur la manière de collaborer avec GARDD-MALI.",
          "Funders, NGOs and technical partners: let’s talk about how we can work with GARDD-MALI.")
    b = L(lang, "Devenir partenaire", "Become a partner")
    e = L(lang, "Ou écrivez-nous directement :", "Or email us directly:")
    more = L(lang, "Voir les partenariats", "See partnerships")
    return f'''<section class="cta">{PATTERN}<div class="wrap"><div><h2>{h}</h2><p>{p}</p><p class="email-plain">{e} <a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p></div><div class="actions" style="margin:0"><a class="btn btn-light" href="mailto:{EMAIL}?subject={t["subj_partner"]}">{b}</a><a class="btn btn-ghost" style="border-color:#e9c27e;color:#f6dca6" href="{href("partner", lang, lang)}">{more}</a></div></div></section>'''

def page_hero(kicker, h1, p):
    return f'''<section class="page-hero">{PATTERN}<div class="wrap"><p class="kicker">{kicker}</p><h1>{h1}</h1><p>{p}</p></div></section>'''

def home(lang):
    alt = L(lang, "Illustration d’un paysage sahélien au coucher du soleil", "Illustration of a Sahel landscape at sunset")
    body = f'''<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow">{L(lang,"Organisation de la société civile · Mali","Civil society organization · Mali")}</p>
    <h1>{L(lang,"Recherche et action pour un <em>développement durable</em> au Mali","Research and action for <em>sustainable development</em> in Mali")}</h1>
    <p class="lead">{L(lang,"Le Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) est une organisation de la société civile à but non lucratif, engagée pour l’agroécologie, le climat, la biodiversité, la jeunesse et la résilience des communautés.",
      "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is a non-profit civil society organization committed to agroecology, climate, biodiversity, youth and community resilience.")}</p>
    <div class="actions"><a class="btn btn-primary" href="{href("partner", lang, lang)}">{L(lang,"Devenir partenaire","Partner with us")}</a><a class="btn btn-ghost" href="{href("programmes", lang, lang)}">{L(lang,"Découvrir nos programmes","Explore our programmes")}</a></div>
  </div>
  <div class="hero-art">{LANDSCAPE.replace("{alt}", alt)}
    <div class="badge"><strong>GARDD-MALI</strong>{L(lang,"Groupe Action Recherche pour le Développement Durable au Mali","Action Research Group for Sustainable Development in Mali")}</div>
  </div>
</div></section>
<section class="mission-band"><div class="wrap">{MARK}<p>{L(lang,"Relier la recherche et l’action de terrain pour un développement durable, porté avec et pour les communautés du Mali.",
  "Linking research and field action for sustainable development, carried out with and for the communities of Mali.")}</p></div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Nos domaines d’intervention","Our focus areas")}</p><h2>{L(lang,"Six axes pour un avenir durable","Six focus areas for a sustainable future")}</h2><p>{L(lang,"L’action de GARDD-MALI s’articule autour de six domaines complémentaires.","GARDD-MALI’s work is organised around six complementary areas.")}</p></div>
  {focus_cards(lang)}
</div></section>
<section class="section section-alt"><div class="wrap split" style="align-items:center">
  <div class="prose"><p class="kicker">{L(lang,"Temps fort institutionnel","Institutional highlight")}</p><h2>{L(lang,"Reçu à l’Ambassade des Pays-Bas au Mali","Received at the Embassy of the Netherlands in Mali")}</h2><p>{L(lang,"Le 29 juillet 2026, GARDD-MALI a été reçu à l’Ambassade des Pays-Bas au Mali.","On July 29, 2026, GARDD-MALI was received at the Embassy of the Netherlands in Mali.")}</p><a class="btn btn-ghost" href="{href("results", lang, lang)}">{L(lang,"Voir les résultats de terrain","See field results")}</a></div>
  <div class="milestone"><div class="date"><span class="d">29</span><span class="m">{L(lang,"juillet 2026","July 2026")}</span></div><div class="body"><p class="kicker">{L(lang,"Rencontre institutionnelle","Institutional meeting")}</p><h2 style="font-size:1.45rem">{L(lang,"Reçu à l’Ambassade des Pays-Bas au Mali, 29 juillet 2026","Received at the Embassy of the Netherlands in Mali, July 29, 2026")}</h2><p style="margin:0;color:var(--muted)">{L(lang,"Photos et récit de cette rencontre : à venir.","Photos and story from this meeting: coming soon.")}</p></div></div>
</div></section>
{cta_band(lang)}'''
    title = L(lang, "GARDD-MALI · Développement durable au Mali", "GARDD-MALI · Sustainable development in Mali")
    desc = L(lang, "Groupe Action Recherche pour le Développement Durable au Mali : agroécologie, action climatique, biodiversité, jeunesse et résilience communautaire.",
             "Groupe Action Recherche pour le Développement Durable au Mali: agroecology, climate action, biodiversity, youth and community resilience.")
    return title, desc, body

def about(lang):
    ph = L(lang, "Emplacement réservé", "Placeholder")
    body = page_hero(L(lang,"À propos","About"), L(lang,"Qui sommes-nous ?","Who we are"),
        L(lang,"Une organisation de la société civile à but non lucratif, basée au Mali, qui associe recherche et action pour le développement durable.",
          "A non-profit civil society organization based in Mali that brings together research and action for sustainable development.")) + f'''
<section class="section"><div class="wrap split">
  <div class="prose"><p class="kicker">{L(lang,"L’organisation","The organization")}</p><h2>GARDD-MALI</h2>
    <p>{L(lang,"Le Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) est une organisation de la société civile à but non lucratif basée au Mali.",
      "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is a non-profit civil society organization based in Mali.")}</p>
    <p>{L(lang,"Son nom dit sa vocation : mener une action et une recherche tournées vers le développement durable, au service des communautés.",
      "Its name reflects its vocation: to carry out action and research focused on sustainable development, in the service of communities.")}</p>
    <p class="note">{L(lang,"Présentation détaillée, historique et informations d’enregistrement : à compléter avec GARDD-MALI.",
      "Detailed presentation, history and registration information: to be completed with GARDD-MALI.")}</p>
  </div>
  <div class="prose"><p class="kicker">{L(lang,"Mission et approche","Mission and approach")}</p><h2>{L(lang,"Recherche et action","Research and action")}</h2>
    <p>{L(lang,"GARDD-MALI intervient dans six domaines : l’agroécologie, l’action climatique, la restauration de la biodiversité, l’engagement des jeunes, la résilience communautaire et le développement durable.",
      "GARDD-MALI works in six areas: agroecology, climate action, biodiversity restoration, youth engagement, community resilience and sustainable development.")}</p>
    <p>{L(lang,"L’approche « action recherche » associe la réflexion et l’analyse aux initiatives menées sur le terrain.",
      "The “action research” approach combines reflection and analysis with initiatives carried out in the field.")}</p>
    <a class="btn btn-ghost" href="{href("programmes", lang, lang)}">{L(lang,"Voir les programmes","See the programmes")}</a>
  </div>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Gouvernance","Governance")}</p><h2>{L(lang,"Notre équipe","Our team")}</h2></div>
  <div class="team">
    <div class="person"><div class="avatar" aria-hidden="true">SK</div><h3>Salif KONE</h3><p class="role">{L(lang,"Président","President")}</p></div>
    <div class="person placeholder"><div class="avatar" aria-hidden="true">+</div><h3>{L(lang,"Membre de l’équipe","Team member")}</h3><p class="role">{L(lang,"À compléter","To be completed")}</p><p style="margin:.6rem 0 0"><span class="pill">{ph}</span></p></div>
    <div class="person placeholder"><div class="avatar" aria-hidden="true">+</div><h3>{L(lang,"Membre de l’équipe","Team member")}</h3><p class="role">{L(lang,"À compléter","To be completed")}</p><p style="margin:.6rem 0 0"><span class="pill">{ph}</span></p></div>
  </div>
</div></section>
{cta_band(lang)}'''
    return (L(lang,"À propos · GARDD-MALI","About · GARDD-MALI"),
            L(lang,"Présentation de GARDD-MALI, organisation de la société civile à but non lucratif basée au Mali, présidée par Salif KONE.",
              "About GARDD-MALI, a non-profit civil society organization based in Mali, led by its President Salif KONE."), body)

def programmes(lang):
    items = []
    for i,(ic, anchor, fr, en, dfr, den) in enumerate(FOCUS,1):
        items.append(f'''<article class="prog" id="{anchor}"><div class="icon">{icon(ic)}</div><div><p class="kicker">{L(lang,"Axe","Focus area")} 0{i}</p><h2>{L(lang,fr,en)}</h2><p>{L(lang,dfr,den)}</p><p class="todo"><span class="pill">{L(lang,"À compléter","To be completed")}</span> {L(lang,"Activités, projets et photos de ce programme : à fournir par GARDD-MALI.","Activities, projects and photos for this programme: to be provided by GARDD-MALI.")}</p></div></article>''')
    body = page_hero("Programmes", L(lang,"Nos programmes","Our programmes"),
        L(lang,"Six domaines d’intervention complémentaires au service du développement durable au Mali.",
          "Six complementary focus areas serving sustainable development in Mali.")) + f'''
<section class="section"><div class="wrap">{"".join(items)}</div></section>
{cta_band(lang)}'''
    return (L(lang,"Programmes · GARDD-MALI","Programmes · GARDD-MALI"),
            L(lang,"Les six programmes de GARDD-MALI : agroécologie, action climatique, restauration de la biodiversité, engagement des jeunes, résilience communautaire et développement durable.",
              "GARDD-MALI’s six programmes: agroecology, climate action, biodiversity restoration, youth engagement, community resilience and sustainable development."), body)

def results(lang):
    photos = "".join(f'''<div class="photo-ph">{icon("photo")}<span>{L(lang,"Photo de terrain","Field photo")}</span><span class="pill">{L(lang,"Emplacement réservé","Placeholder")}</span></div>''' for _ in range(3))
    stories = "".join(f'''<article class="story"><p style="margin:0 0 .6rem"><span class="pill">{L(lang,"Emplacement réservé","Placeholder")}</span></p><h3>{L(lang,"Récit de terrain","Field story")} {i}</h3><p>{L(lang,"Cet espace accueillera un récit d’activité ou de projet fourni par GARDD-MALI.","This space will hold an activity or project story provided by GARDD-MALI.")}</p></article>''' for i in range(1,4))
    body = page_hero(L(lang,"Résultats","Field Results"), L(lang,"Résultats de terrain","Field results"),
        L(lang,"Temps forts institutionnels, photos et récits des activités menées sur le terrain.",
          "Institutional highlights, photos and stories from activities carried out in the field.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Temps fort","Highlight")}</p><h2>{L(lang,"Une rencontre institutionnelle","An institutional meeting")}</h2></div>
  <div class="milestone"><div class="date"><span class="d">29</span><span class="m">{L(lang,"juillet 2026","July 2026")}</span></div><div class="body"><h2>{L(lang,"Reçu à l’Ambassade des Pays-Bas au Mali, 29 juillet 2026","Received at the Embassy of the Netherlands in Mali, July 29, 2026")}</h2><p style="margin:0;color:var(--muted)">{L(lang,"Photos et récit de cette rencontre : à venir.","Photos and story from this meeting: coming soon.")}</p></div></div>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">Photos</p><h2>{L(lang,"Galerie de terrain","Field gallery")}</h2><p>{L(lang,"Les photos des activités de GARDD-MALI seront publiées ici.","Photos of GARDD-MALI’s activities will be published here.")}</p></div>
  <div class="photo-grid">{photos}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Récits","Stories")}</p><h2>{L(lang,"Récits de terrain","Field stories")}</h2></div>
  <div class="photo-grid">{stories}</div>
</div></section>
{cta_band(lang)}'''
    return (L(lang,"Résultats de terrain · GARDD-MALI","Field Results · GARDD-MALI"),
            L(lang,"Résultats de terrain de GARDD-MALI, dont la réception à l’Ambassade des Pays-Bas au Mali le 29 juillet 2026.",
              "GARDD-MALI field results, including the reception at the Embassy of the Netherlands in Mali on July 29, 2026."), body)

def publications(lang):
    cats = [
      (L(lang,"Rapports annuels","Annual reports"), L(lang,"Bilans annuels des activités de l’organisation.","Yearly reviews of the organization’s activities.")),
      (L(lang,"Notes de politique","Policy briefs"), L(lang,"Analyses et recommandations issues des travaux de recherche-action.","Analyses and recommendations from action-research work.")),
      (L(lang,"Documents de terrain (PDF)","Field documents (PDF)"), L(lang,"Rapports de projets, fiches et supports produits sur le terrain.","Project reports, briefs and materials produced in the field.")),
    ]
    rows = "".join(f'''<div class="pub"><div class="doc-icon" aria-hidden="true">PDF</div><div><h3>{c}</h3><p>{d}</p></div><div class="status"><span class="pill">{L(lang,"À venir","Coming soon")}</span></div></div>''' for c,d in cats)
    body = page_hero("Publications", "Publications",
        L(lang,"Rapports, notes de politique et documents de terrain de GARDD-MALI.",
          "GARDD-MALI reports, policy briefs and field documents.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Bibliothèque","Library")}</p><h2>{L(lang,"Documents à télécharger","Documents to download")}</h2><p>{L(lang,"Cette page est prête à accueillir les publications de GARDD-MALI. Les rubriques ci-dessous sont des emplacements réservés en attendant les documents officiels.","This page is ready to host GARDD-MALI’s publications. The sections below are placeholders until the official documents are provided.")}</p></div>
  <div class="pub-list">{rows}</div>
</div></section>
{cta_band(lang)}'''
    return ("Publications · GARDD-MALI",
            L(lang,"Publications de GARDD-MALI : rapports annuels, notes de politique et documents de terrain.",
              "GARDD-MALI publications: annual reports, policy briefs and field documents."), body)

def partner(lang):
    t = T[lang]
    types = [
      (L(lang,"Bailleurs et partenaires financiers","Funders and financial partners"), L(lang,"Soutenir des initiatives de développement durable portées par une organisation de la société civile malienne.","Support sustainable development initiatives led by a Malian civil society organization.")),
      (L(lang,"ONG et organisations de la société civile","NGOs and civil society organizations"), L(lang,"Mutualiser les expériences et mener des actions conjointes sur le terrain.","Share experience and carry out joint action in the field.")),
      (L(lang,"Partenaires techniques et de recherche","Technical and research partners"), L(lang,"Apporter une expertise technique ou scientifique aux travaux d’action recherche.","Contribute technical or scientific expertise to action-research work.")),
    ]
    cards = "".join(f'<div class="ptype"><h3>{a}</h3><p>{b}</p></div>' for a,b in types)
    steps = [
      L(lang,"Écrivez-nous par e-mail en présentant votre organisation.","Email us with a short introduction to your organization."),
      L(lang,"Nous échangeons sur vos priorités et les domaines de collaboration possibles.","We discuss your priorities and possible areas of collaboration."),
      L(lang,"Nous définissons ensemble les modalités d’un partenariat.","Together we define how a partnership could work."),
    ]
    links = "".join(f'<li><a href="{href("programmes", lang, lang)}#{a}">{L(lang,fr,en)}</a></li>' for _,a,fr,en,_,_ in FOCUS)
    body = page_hero(L(lang,"Partenariats","Partner With Us"), L(lang,"Devenir partenaire de GARDD-MALI","Partner with GARDD-MALI"),
        L(lang,"GARDD-MALI souhaite collaborer avec les bailleurs, les ONG et les partenaires techniques qui partagent son engagement pour le développement durable.",
          "GARDD-MALI welcomes collaboration with funders, NGOs and technical partners who share its commitment to sustainable development.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Collaborer","Collaborate")}</p><h2>{L(lang,"Avec qui souhaitons-nous travailler ?","Who we hope to work with")}</h2></div>
  <div class="partner-types">{cards}</div>
</div></section>
<section class="section section-alt"><div class="wrap split">
  <div class="prose"><p class="kicker">{L(lang,"Domaines de collaboration","Areas of collaboration")}</p><h2>{L(lang,"Six domaines pour agir ensemble","Six areas for working together")}</h2>
    <ul style="padding-left:1.2rem;color:var(--muted);line-height:2">{links}</ul></div>
  <div class="prose"><p class="kicker">{L(lang,"Comment faire","How it works")}</p><h2>{L(lang,"Proposer un partenariat","Propose a partnership")}</h2>
    <ol class="steps">{"".join(f"<li><span>{s}</span></li>" for s in steps)}</ol>
    <div class="actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={t["subj_partner"]}">{L(lang,"Écrire à GARDD-MALI","Email GARDD-MALI")}</a></div>
    <p style="margin-top:1rem;color:var(--muted)">{L(lang,"Adresse e-mail :","Email address:")} <a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p>
  </div>
</div></section>'''
    return (L(lang,"Partenariats · GARDD-MALI","Partner With Us · GARDD-MALI"),
            L(lang,"Partenariats avec GARDD-MALI pour les bailleurs, ONG et partenaires techniques.",
              "Partnerships with GARDD-MALI for funders, NGOs and technical partners."), body)

def contact(lang):
    t = T[lang]
    body = page_hero("Contact", L(lang,"Nous contacter","Contact us"),
        L(lang,"Une question, une proposition de partenariat ? Écrivez-nous ou appelez-nous.",
          "A question or a partnership proposal? Write to us or call us.")) + f'''
<section class="section"><div class="wrap contact-grid">
  <div class="contact-card">
    <h2>{L(lang,"Coordonnées","Contact details")}</h2>
    <ul class="contact-list">
      <li><span class="ci">{icon("mail")}</span><span><span class="lbl">E-mail</span><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></span></li>
      <li><span class="ci">{icon("phone")}</span><span><span class="lbl">{L(lang,"Téléphone","Phone")}</span><a href="tel:+22375830310">+223 75 83 03 10</a></span></li>
      <li><span class="ci">{icon("phone")}</span><span><span class="lbl">{L(lang,"Téléphone","Phone")}</span><a href="tel:+22370583654">+223 70 58 36 54</a></span></li>
      <li><span class="ci">{icon("pin")}</span><span><span class="lbl">{L(lang,"Localisation","Location")}</span><span>Mali</span></span></li>
    </ul>
    <div class="actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={t["subj_contact"]}">{L(lang,"Envoyer un e-mail","Send an email")}</a></div>
    <p class="note" style="margin-top:1.4rem">{L(lang,"L’adresse du bureau et les horaires d’ouverture pourront être ajoutés ici.","The office address and opening hours can be added here.")}</p>
  </div>
  <div class="contact-card">
    <h2>{L(lang,"Suivez-nous","Follow us")}</h2>
    <p style="color:var(--muted)">{L(lang,"Retrouvez GARDD-MALI sur les réseaux sociaux.","Find GARDD-MALI on social media.")}</p>
    {socials_html()}
  </div>
</div></section>'''
    return ("Contact · GARDD-MALI",
            L(lang,"Contacter GARDD-MALI par e-mail ou par téléphone.", "Contact GARDD-MALI by email or phone."), body)

BUILDERS = {"home": home, "about": about, "programmes": programmes, "results": results,
            "publications": publications, "partner": partner, "contact": contact}

FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="13" fill="#1f4a33"/><circle cx="24" cy="17" r="7" fill="#c8913a"/><path d="M24 40V25" stroke="#f4efe4" stroke-width="2.4" stroke-linecap="round"/><path d="M24 31c-5 0-8-3-8.5-7.5 5 0 8 3 8.5 7.5z" fill="#9cc49a"/><path d="M24 27.5c4.5 0 7.5-2.8 8-7-4.5 0-7.5 2.8-8 7z" fill="#cfe3c6"/><path d="M9 40c5-2.5 10-2.5 15 0s10 2.5 15 0" stroke="#c8913a" stroke-width="2" fill="none" stroke-linecap="round"/></svg>
'''

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(root, "en"), exist_ok=True)
    os.makedirs(os.path.join(root, "assets"), exist_ok=True)
    for key, fr, en in PAIRS:
        for lang, path in (("fr", fr), ("en", en)):
            title, desc, body = BUILDERS[key](lang)
            with open(os.path.join(root, path), "w", encoding="utf-8") as f:
                f.write(layout(lang, key, title, desc, body))
    with open(os.path.join(root, "assets", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    open(os.path.join(root, ".nojekyll"), "w").close()
    print("built 14 pages")

if __name__ == "__main__":
    main()
