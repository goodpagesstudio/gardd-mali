#!/usr/bin/env python3
"""Generates the GARDD-MALI static bilingual site. Run from repo root."""
import os
import json

BASE = "https://goodpagesstudio.github.io/gardd-mali/"
EMAIL = "registrygarddmali.youth@gmail.com"
WHATSAPP_URL = "https://wa.me/22370583654"
WHATSAPP_NUM = "+223 70 58 36 54"
FULL_NAME = "GARDD-MALI — Groupe Action Recherche pour le Développement Durable au Mali"

PAIRS = [
    ("home", "index.html", "en/index.html"),
    ("about", "a-propos.html", "en/about.html"),
    ("programmes", "programmes.html", "en/programmes.html"),
    ("results", "resultats.html", "en/results.html"),
    ("publications", "publications.html", "en/publications.html"),
    ("events", "evenements.html", "en/events.html"),
    ("partner", "partenariats.html", "en/partner.html"),
    ("support", "nous-soutenir.html", "en/support.html"),
    ("contact", "contact.html", "en/contact.html"),
    ("legal", "mentions-legales.html", "en/legal-notice.html"),
    ("privacy", "confidentialite.html", "en/privacy.html"),
]
NL_FILES = {
    "home": "nl/index.html",
    "about": "nl/about.html",
    "results": "nl/results.html",
    "partner": "nl/partner.html",
}
ES_FILES = {
    "home": "es/index.html",
    "about": "es/about.html",
    "results": "es/results.html",
    "partner": "es/partner.html",
}
NAV = {
    "fr": [("home", "Accueil"), ("about", "À propos"), ("programmes", "Programmes"), ("results", "Résultats"),
           ("publications", "Publications"), ("events", "Événements"), ("partner", "Partenariats"), ("support", "Soutenir"), ("contact", "Contact")],
    "en": [("home", "Home"), ("about", "About"), ("programmes", "Programmes"), ("results", "Results"),
           ("publications", "Publications"), ("events", "Events"), ("partner", "Partner"), ("support", "Support"), ("contact", "Contact")],
    "nl": [("home", "Home"), ("about", "Over ons"), ("programmes", 'Programma’s <span class="en-tag">(EN)</span>'), ("results", "Resultaten"),
           ("publications", 'Publicaties <span class="en-tag">(EN)</span>'), ("events", 'Evenementen <span class="en-tag">(EN)</span>'), ("partner", "Samenwerken"), ("support", 'Steun ons <span class="en-tag">(EN)</span>'), ("contact", 'Contact <span class="en-tag">(EN)</span>')],
    "es": [("home", "Inicio"), ("about", "Nosotros"), ("programmes", 'Programas <span class="en-tag">(EN)</span>'), ("results", "Resultados"),
           ("publications", 'Publicaciones <span class="en-tag">(EN)</span>'), ("events", 'Eventos <span class="en-tag">(EN)</span>'), ("partner", "Alianzas"), ("support", 'Apoyar <span class="en-tag">(EN)</span>'), ("contact", 'Contacto <span class="en-tag">(EN)</span>')],
}
FILE = {
    k: {
        "fr": fr,
        "en": en,
        **({"nl": NL_FILES[k]} if k in NL_FILES else {}),
        **({"es": ES_FILES[k]} if k in ES_FILES else {}),
    }
    for k, fr, en in PAIRS
}

def href(key, target_lang, from_lang):
    if target_lang in ("nl", "es") and target_lang not in FILE[key]:
        f = FILE[key]["en"]
    else:
        f = FILE[key][target_lang]
    if from_lang in ("en", "nl", "es"):
        return "../" + f
    return f

def switch_href(key, target_lang, from_lang):
    if target_lang in ("nl", "es") and target_lang not in FILE[key]:
        f = FILE["home"][target_lang]
    else:
        f = FILE[key][target_lang]
    if from_lang in ("en", "nl", "es"):
        return "../" + f
    return f

def asset(path, lang):
    return ("../" if lang in ("en", "nl", "es") else "") + path

def L(lang, fr, en, nl=None, es=None):
    if lang == "fr":
        return fr
    if lang == "nl" and nl is not None:
        return nl
    if lang == "es" and es is not None:
        return es
    return en

LOGO_ALT = "GARDD-MALI — Groupe Action Recherche pour le Développement Durable au Mali"

def nav_brand(lang):
    """Navbar brand: official circular emblem + GARDD-MALI wordmark."""
    return (f'<img class="emblem" src="{asset("assets/img/emblem.png", lang)}" width="512" height="512" alt="">'
            '<span class="brand-text"><span class="brand-name">GARDD-MALI</span>'
            f'<span class="brand-sub">{L(lang, "Développement durable au Mali", "Sustainable development in Mali", "Duurzame ontwikkeling in Mali", "Desarrollo sostenible en Malí")}</span></span>')

def lockup(lang, cls="logo-lockup"):
    """Official horizontal lockup (emblem + full name)."""
    return f'<img class="{cls}" src="{asset("assets/img/logo-horizontal.png", lang)}" width="1200" height="413" alt="{LOGO_ALT}" decoding="async">'

def icon(name):
    s = 'fill="none" stroke="#1e5c2c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    P = {
      "agro": f'<path d="M12 21V11" {s}/><path d="M12 13c-4 0-6.5-2.5-7-6.5 4 0 6.5 2.5 7 6.5z" {s}/><path d="M12 10c3.5 0 6-2.3 6.5-6-3.5 0-6 2.3-6.5 6z" {s}/><path d="M4 21h16" {s}/>',
      "climate": f'<circle cx="12" cy="12" r="4" {s}/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" {s}/>',
      "social": f'<path d="M4 20V10l8-6 8 6v10" {s}/><path d="M9 20v-6h6v6" {s}/>',
      "rights": f'<path d="M12 3l7.5 3v5.5c0 4.6-3.1 8-7.5 9.5-4.4-1.5-7.5-4.9-7.5-9.5V6z" {s}/><path d="M9 12l2.2 2.2L15.5 10" {s}/>',
      "youth": f'<circle cx="9" cy="8" r="3" {s}/><circle cx="16.5" cy="9.5" r="2.4" {s}/><path d="M3.5 19c.5-3.5 2.7-5.5 5.5-5.5s5 2 5.5 5.5" {s}/><path d="M15 14.2c2.6 0 4.6 1.6 5.2 4.8" {s}/>',
      "gov": f'<path d="M4 10h16M6 10v8M10 10v8M14 10v8M18 10v8M3 18h18M12 4l8 4H4z" {s}/>',
      "mail": f'<rect x="3" y="5" width="18" height="14" rx="2.5" {s}/><path d="M3.5 7l8.5 6 8.5-6" {s}/>',
      "phone": f'<path d="M5 4h3.5l1.8 4.5-2.2 1.4a11 11 0 0 0 5.9 5.9l1.4-2.2L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A15.5 15.5 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z" {s}/>',
      "pin": f'<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z" {s}/><circle cx="12" cy="10" r="2.4" {s}/>',
      "photo": f'<rect x="3" y="5" width="18" height="14" rx="2.5" {s}/><circle cx="9" cy="10" r="1.8" {s}/><path d="M4 17l5-4.5 4 3.5 3-2.5 4 3.5" {s}/>',
      "people": f'<circle cx="12" cy="8" r="3.2" {s}/><path d="M5 20c.6-3.6 3.2-5.6 7-5.6s6.4 2 7 5.6" {s}/>',
      "whatsapp": '<path fill="#1e5c2c" d="M12 2.5a9.3 9.3 0 0 0-8 14.1L2.6 21.4l4.9-1.3A9.3 9.3 0 1 0 12 2.5zm0 1.8a7.5 7.5 0 1 1-3.9 13.9l-.4-.2-2.6.7.7-2.5-.3-.4A7.5 7.5 0 0 1 12 4.3zm-3.1 3.6c-.2 0-.5.1-.7.4-.3.3-.9.9-.9 2.1s.9 2.4 1 2.6c.1.2 1.8 2.9 4.5 3.9 2.2.9 2.7.7 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3l-1.8-.9c-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.3-.1-1.1-.4-2.1-1.3-.8-.7-1.3-1.5-1.5-1.8-.1-.3 0-.4.1-.5l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4z"/>',
      "bank": f'<path d="M4 10h16M6 10v7M10 10v7M14 10v7M18 10v7M3 17h18M12 4l8 4H4z" {s}/>',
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


def wa_link(lang):
    label = f"WhatsApp : {WHATSAPP_NUM}" if lang == "fr" else f"WhatsApp: {WHATSAPP_NUM}"
    return f'<a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer">{label}</a>'

def wa_button(lang, cls="btn-whatsapp"):
    label = L(lang, "Écrire sur WhatsApp", "Message us on WhatsApp", "Stuur ons een WhatsApp-bericht", "Escríbenos por WhatsApp")
    ico = '<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.5a9.3 9.3 0 0 0-8 14.1L2.6 21.4l4.9-1.3A9.3 9.3 0 1 0 12 2.5zm0 1.8a7.5 7.5 0 1 1-3.9 13.9l-.4-.2-2.6.7.7-2.5-.3-.4A7.5 7.5 0 0 1 12 4.3zm-3.1 3.6c-.2 0-.5.1-.7.4-.3.3-.9.9-.9 2.1s.9 2.4 1 2.6c.1.2 1.8 2.9 4.5 3.9 2.2.9 2.7.7 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3l-1.8-.9c-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.3-.1-1.1-.4-2.1-1.3-.8-.7-1.3-1.5-1.5-1.8-.1-.3 0-.4.1-.5l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4z"/></svg>'
    return f'<a class="btn {cls}" href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer">{ico}{label}</a>'

def public_url(path):
    if path == "index.html":
        return BASE
    if path == "en/index.html":
        return BASE + "en/"
    if path == "nl/index.html":
        return BASE + "nl/"
    if path == "es/index.html":
        return BASE + "es/"
    return BASE + path

def jsonld(lang):
    sikasso = {"@type": "PostalAddress", "streetAddress": "Quartier Kamalé Sirakoro, Route de Koutiala",
               "addressLocality": "Sikasso", "addressCountry": "ML"}
    bamako = {"@type": "PostalAddress", "streetAddress": "Faladiè, près de l’IJA",
              "addressLocality": "Bamako", "addressCountry": "ML"}
    data = {
        "@context": "https://schema.org",
        "@type": "NGO",
        "name": "GARDD-MALI",
        "alternateName": "Groupe Action Recherche pour le Développement Durable au Mali",
        "url": public_url(FILE["home"][lang]),
        "logo": BASE + "assets/img/emblem.png",
        "image": BASE + "assets/img/og-gardd-mali.png",
        "email": EMAIL,
        "telephone": "+223 75 83 03 10",
        "areaServed": {"@type": "Country", "name": "Mali"},
        "contactPoint": [
            {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+223 75 83 03 10",
             "email": EMAIL, "areaServed": "ML", "availableLanguage": ["fr", "en"]},
            {"@type": "ContactPoint", "contactType": "WhatsApp", "telephone": WHATSAPP_NUM,
             "url": WHATSAPP_URL, "areaServed": "ML", "availableLanguage": ["fr", "en"]},
        ],
        "address": [sikasso, bamako],
        "location": [
            {"@type": "Place", "name": L(lang, "Siège social — Sikasso", "Head office — Sikasso", "Hoofdkantoor — Sikasso", "Sede social — Sikasso"), "address": sikasso},
            {"@type": "Place", "name": L(lang, "Bureau de coordination — Bamako", "Coordination office — Bamako", "Coördinatiekantoor — Bamako", "Oficina de coordinación — Bamako"), "address": bamako},
        ],
        "sameAs": [u for _, u in SOCIALS],
    }
    if lang in ("nl", "es"):
        data["inLanguage"] = lang
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n</script>\n'

def socials_html():
    items = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{SOCIAL_ICONS[n]}<span>{n}</span></a></li>' for n, u in SOCIALS)
    return f'<ul class="socials">{items}</ul>'

T = {
 "fr": dict(skip="Aller au contenu", menu="Menu", nav_label="Navigation principale", lang_label="Langue",
            foot_about="Groupe Action Recherche pour le Développement Durable au Mali. Des communautés actrices de leur développement humain et environnemental durable.",
            foot_reg="Association à but non lucratif · Récépissé n° 2021-138/PC-Sik",
            foot_links="Pages", foot_contact="Contact", follow="Suivez-nous",
            credit='Site réalisé par <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", legal_label="Informations légales",
            legal_links=(("legal", "Mentions légales"), ("privacy", "Confidentialité et cookies")),
            subj_partner="Partenariat%20avec%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI",
            subj_support="Soutenir%20GARDD-MALI"),
 "en": dict(skip="Skip to content", menu="Menu", nav_label="Main navigation", lang_label="Language",
            foot_about="Action Research Group for Sustainable Development in Mali. Communities driving their own sustainable human and environmental development.",
            foot_reg="Non-profit association · Receipt No. 2021-138/PC-Sik",
            foot_links="Pages", foot_contact="Contact", follow="Follow us",
            credit='Site by <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", legal_label="Legal information",
            legal_links=(("legal", "Legal Notice"), ("privacy", "Privacy &amp; Cookies")),
            subj_partner="Partnership%20with%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI",
            subj_support="Supporting%20GARDD-MALI"),
 "nl": dict(skip="Ga naar inhoud", menu="Menu", nav_label="Hoofdnavigatie", lang_label="Taal",
            foot_about="Groupe Action Recherche pour le Développement Durable au Mali. Gemeenschappen die zelf richting geven aan hun duurzame menselijke en ecologische ontwikkeling.",
            foot_reg="Vereniging zonder winstoogmerk · Registratiebewijs nr. 2021-138/PC-Sik",
            foot_links="Pagina’s", foot_contact="Contact", follow="Volg ons",
            credit='Website door <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", legal_label="Juridische informatie",
            legal_links=(("legal", 'Juridische kennisgeving <span class="en-tag">(EN)</span>'), ("privacy", 'Privacy &amp; cookies <span class="en-tag">(EN)</span>')),
            subj_partner="Partnership%20with%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI",
            subj_support="Supporting%20GARDD-MALI"),
 "es": dict(skip="Ir al contenido", menu="Menú", nav_label="Navegación principal", lang_label="Idioma",
            foot_about="Groupe Action Recherche pour le Développement Durable au Mali. Comunidades protagonistas de su propio desarrollo humano y ambiental sostenible.",
            foot_reg="Asociación sin ánimo de lucro · Recibo de registro n.º 2021-138/PC-Sik",
            foot_links="Páginas", foot_contact="Contacto", follow="Síguenos",
            credit='Sitio web por <a href="https://goodpagesstudio.github.io/">Good Pages Studio</a>',
            rights="© 2026 GARDD-MALI", legal_label="Información legal",
            legal_links=(("legal", 'Aviso legal <span class="en-tag">(EN)</span>'), ("privacy", 'Privacidad y cookies <span class="en-tag">(EN)</span>')),
            subj_partner="Partnership%20with%20GARDD-MALI", subj_contact="Contact%20GARDD-MALI",
            subj_support="Supporting%20GARDD-MALI"),
}

def layout(lang, key, title, desc, body):
    t = T[lang]
    fr_file, en_file = FILE[key]["fr"], FILE[key]["en"]
    cur_file = FILE[key][lang]
    cur_url, fr_url, en_url = public_url(cur_file), public_url(fr_file), public_url(en_file)
    nav = "".join(
        f'<li><a href="{href(k, lang, lang)}"{" aria-current=\"page\"" if k == key else ""}>{label}</a></li>'
        for k, label in NAV[lang])
    def langitem(code):
        if code == lang:
            return f'<span aria-current="true" lang="{code}">{code.upper()}</span>'
        label = {"fr": "Français", "en": "English", "nl": "Nederlands", "es": "Español"}[code]
        return f'<a href="{switch_href(key, code, lang)}" lang="{code}" hreflang="{code}" aria-label="{label}">{code.upper()}</a>'
    switch = f'<div class="lang" role="group" aria-label="{t["lang_label"]}">{langitem("fr")}<span class="sep" aria-hidden="true">|</span>{langitem("en")}<span class="sep" aria-hidden="true">|</span>{langitem("nl")}<span class="sep" aria-hidden="true">|</span>{langitem("es")}</div>'
    home = href("home", lang, lang)
    foot_links = "".join(f'<li><a href="{href(k, lang, lang)}">{label}</a></li>' for k, label in NAV[lang])
    legal_links = "".join(
        f'<li><a href="{href(k, lang, lang)}"{" aria-current=\"page\"" if k == key else ""}>{label}</a></li>'
        for k, label in t["legal_links"])
    og_locale = {"fr": "fr_FR", "en": "en_US", "nl": "nl_NL", "es": "es_ES"}[lang]
    nl_alt_tag = f'\n<link rel="alternate" hreflang="nl" href="{public_url(FILE[key]["nl"])}">' if "nl" in FILE[key] else ""
    es_alt_tag = f'\n<link rel="alternate" hreflang="es" href="{public_url(FILE[key]["es"])}">' if "es" in FILE[key] else ""
    seat = L(lang, "Siège social : Sikasso, Quartier Kamalé Sirakoro, Route de Koutiala",
             "Head office: Sikasso, Kamalé Sirakoro District, Koutiala Road",
             "Hoofdkantoor: Sikasso, Quartier Kamalé Sirakoro, Route de Koutiala",
             "Sede social: Sikasso, Quartier Kamalé Sirakoro, Route de Koutiala")
    coord = L(lang, "Bureau de coordination : Bamako, Faladiè, près de l’IJA",
              "Coordination office: Bamako, Faladiè, near the IJA",
              "Coördinatiekantoor: Bamako, Faladiè, nabij het IJA",
              "Oficina de coordinación: Bamako, Faladiè, cerca del IJA")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2E7D3A">
<link rel="canonical" href="{cur_url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{en_url}">{nl_alt_tag}{es_alt_tag}
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{og_locale}">
<meta property="og:url" content="{cur_url}">
<meta property="og:site_name" content="GARDD-MALI">
<meta property="og:image" content="{BASE}assets/img/og-gardd-mali.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{FULL_NAME}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}assets/img/og-gardd-mali.png">
<meta name="twitter:image:alt" content="{FULL_NAME}">
{jsonld(lang) if key == "home" else ""}<link rel="icon" href="{asset("assets/favicon-32.png", lang)}" type="image/png" sizes="32x32">
<link rel="icon" href="{asset("assets/favicon-64.png", lang)}" type="image/png" sizes="64x64">
<link rel="icon" href="{asset("assets/icon-192.png", lang)}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{asset("assets/apple-touch-icon.png", lang)}">
<link rel="preload" href="{asset("assets/fonts/fraunces.ttf", lang)}" as="font" type="font/ttf" crossorigin>
<link rel="preload" href="{asset("assets/fonts/inter.ttf", lang)}" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="{asset("style.css", lang)}">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{home}" aria-label="GARDD-MALI">{nav_brand(lang)}</a>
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
      <a class="brand footer-brand" href="{home}" aria-label="GARDD-MALI">{lockup(lang, "logo-lockup logo-footer")}</a>
      <p>{t["foot_about"]}</p>
      <p class="footer-reg">{t["foot_reg"]}</p>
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
        <li>{seat}</li>
        <li>{coord}</li>
        <li><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></li>
        <li><a href="tel:+22375830310">+223 75 83 03 10</a></li>
        <li><a href="tel:+22396102042">+223 96 10 20 42</a></li>
        <li>{wa_link(lang)}</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom"><span>{t["rights"]}</span><nav class="footer-legal" aria-label="{t["legal_label"]}"><ul>{legal_links}</ul></nav><span>{t["credit"]}</span></div>
</footer>
<script>
(function(){{
  var btn=document.querySelector('.menu-btn'), nav=document.getElementById('site-nav');
  if(!btn||!nav) return;
  function set(open){{ btn.setAttribute('aria-expanded', open?'true':'false'); nav.classList.toggle('is-open', open); }}
  btn.addEventListener('click', function(){{ set(btn.getAttribute('aria-expanded')!=='true'); }});
  document.addEventListener('keydown', function(e){{ if(e.key==='Escape' && btn.getAttribute('aria-expanded')==='true'){{ set(false); btn.focus(); }} }});
  document.addEventListener('click', function(e){{ if(!nav.contains(e.target) && !btn.contains(e.target)) set(false); }});
  window.addEventListener('resize', function(){{ if(window.innerWidth>1180) set(false); }});
}})();
</script>
</body>
</html>
'''

AREAS = [
 ("agro", "agriculture-elevage",
  "Développement agricole et élevage", "Agricultural and livestock development",
  ["Amélioration des techniques agricoles pour renforcer la sécurité alimentaire.",
   "Promotion de l’agriculture durable et de l’élevage comme leviers de développement économique local."],
  ["Improving farming techniques to strengthen food security.",
   "Promoting sustainable agriculture and livestock as levers of local economic development."]),
 ("climate", "environnement-climat",
  "Environnement et changement climatique", "Environment and climate change",
  ["Lutte contre le changement climatique, protection des écosystèmes et gestion durable des ressources naturelles.",
   "Reboisement, réduction des déchets plastiques et préservation de la biodiversité."],
  ["Fighting climate change, protecting ecosystems and managing natural resources sustainably.",
   "Reforestation, plastic waste reduction and biodiversity preservation."]),
 ("social", "services-sociaux",
  "Accès aux services sociaux de base", "Access to basic social services",
  ["Amélioration de l’accès à l’eau potable, à l’assainissement et à l’hygiène.",
   "Développement de l’éducation, de la santé et des services essentiels pour les populations rurales."],
  ["Improving access to safe drinking water, sanitation and hygiene.",
   "Developing education, health and essential services for rural populations."]),
 ("rights", "droits-humains",
  "Promotion des droits humains", "Promotion of human rights",
  ["Sensibilisation à la protection des droits des enfants, des femmes et des jeunes.",
   "Plaidoyer pour la justice sociale et l’égalité des genres."],
  ["Awareness-raising on protecting the rights of children, women and young people.",
   "Advocacy for social justice and gender equality."]),
 ("youth", "fleaux-sociaux",
  "Lutte contre les fléaux sociaux", "Fight against social scourges",
  ["Lutte contre l’immigration irrégulière, la pauvreté et les autres défis socio-économiques.",
   "Programmes d’autonomisation des jeunes et des femmes."],
  ["Fighting irregular migration, poverty and other socio-economic challenges.",
   "Youth and women empowerment programs."]),
 ("gov", "gouvernance-democratique",
  "Renforcement de la gouvernance démocratique", "Strengthening democratic governance",
  ["Actions d’éducation civique et de sensibilisation à la bonne gouvernance.",
   "Participation au renforcement des institutions démocratiques et de l’État de droit."],
  ["Civic education and awareness-raising actions on good governance.",
   "Contributing to strengthening democratic institutions and the rule of law."]),
]

OBJECTIVES = [
 ("01", "Production agricole et élevage", "Agricultural and livestock production",
  "Contribuer à l’amélioration des facteurs de production agricoles et d’élevage.",
  "Contribute to improving agricultural and livestock production factors."),
 ("02", "Climat et environnement", "Climate and environment",
  "Lutter contre le changement climatique, protéger l’environnement et réduire la prolifération des déchets plastiques.",
  "Fight climate change, protect the environment and reduce the spread of plastic waste."),
 ("03", "Services sociaux de base", "Basic social services",
  "Améliorer l’accès à la santé, à l’éducation, à l’eau, à l’hygiène et à l’assainissement.",
  "Improve access to health, education, water, hygiene and sanitation."),
 ("04", "Droits humains", "Human rights",
  "Promouvoir les droits humains, en particulier ceux des enfants, des femmes et des jeunes.",
  "Promote human rights, particularly those of children, women and young people."),
 ("05", "Fléaux sociaux", "Social scourges",
  "Lutter contre l’immigration irrégulière et les autres grands défis qui minent la société.",
  "Fight irregular migration and the other major challenges undermining society."),
 ("06", "Gouvernance démocratique", "Democratic governance",
  "Renforcer la gouvernance démocratique à travers des actions éducatives et de sensibilisation.",
  "Strengthen democratic governance through education and awareness-raising."),
]

DRIVERS = [
 ("Transparence", "Transparency",
  "Gestion claire, responsable et accessible des ressources, des projets et des décisions.",
  "Clear, responsible and accessible management of resources, projects and decisions."),
 ("Redevabilité", "Accountability",
  "Des principes de responsabilité envers les communautés et les partenaires.",
  "Principles of responsibility toward communities and partners."),
 ("Innovation sociale", "Social innovation",
  "Des approches adaptées aux réalités locales pour un impact durable.",
  "Approaches adapted to local realities for lasting impact."),
 ("Engagement communautaire", "Community engagement",
  "Des communautés mobilisées et actrices de chaque étape des projets.",
  "Mobilized communities taking part in every stage of the projects."),
]

VALUES = [
 ("Durabilité", "Sustainability",
  "Engager des actions à long terme qui préservent les ressources naturelles et favorisent un développement viable pour les générations futures.",
  "Undertake long-term actions that preserve natural resources and foster viable development for future generations."),
 ("Inclusion", "Inclusion",
  "Promouvoir la participation active et l’autonomisation de toutes les populations, en particulier les plus vulnérables.",
  "Promote the active participation and empowerment of all populations, especially the most vulnerable."),
 ("Transparence", "Transparency",
  "Assurer une gestion claire, responsable et accessible des ressources, des projets et des décisions.",
  "Ensure clear, responsible and accessible management of resources, projects and decisions."),
 ("Responsabilité", "Responsibility",
  "Mettre en œuvre des initiatives concrètes améliorant les conditions de vie, dans le respect de l’environnement et de l’éthique.",
  "Implement concrete initiatives that improve living conditions, with respect for the environment and ethics."),
 ("Solidarité", "Solidarity",
  "Renforcer la coopération et l’entraide entre les communautés face aux défis sociaux, environnementaux et économiques.",
  "Strengthen cooperation and mutual support between communities facing social, environmental and economic challenges."),
]

WHY = [
 ("Un ancrage local réel", "Genuine local roots",
  "Une présence dans les localités et les régions à travers le Mali, au plus près des communautés.",
  "A presence in localities and regions across Mali, close to communities."),
 ("Une gouvernance participative", "Participatory governance",
  "Les communautés sont actrices, non bénéficiaires passives, de chaque intervention.",
  "Communities are active participants, not passive beneficiaries, in every intervention."),
 ("Une approche multisectorielle", "A multisectoral approach",
  "Agriculture, environnement, services sociaux, droits humains et gouvernance, articulés ensemble.",
  "Agriculture, environment, social services, human rights and governance, working together."),
 ("Une jeunesse et des femmes engagées", "Engaged youth and women",
  "Inclusion, égalité des genres et participation citoyenne au centre de l’action.",
  "Inclusion, gender equality and citizen participation at the center of our action."),
 ("Transparence et redevabilité", "Transparency and accountability",
  "Une gestion claire des ressources, des projets et des décisions.",
  "Clear management of resources, projects and decisions."),
 ("Un cadre légal reconnu", "A recognized legal framework",
  "Une association apolitique, laïque et à but non lucratif.",
  "A non-political, secular, non-profit association."),
]


AREAS_NL = {
    "agriculture-elevage": ("Landbouw- en veeteeltontwikkeling", "Verbetering van landbouwtechnieken om de voedselzekerheid te versterken."),
    "environnement-climat": ("Milieu en klimaatverandering", "Klimaatverandering tegengaan, ecosystemen beschermen en natuurlijke hulpbronnen duurzaam beheren."),
    "services-sociaux": ("Toegang tot sociale basisvoorzieningen", "Verbetering van de toegang tot veilig drinkwater, sanitatie en hygiëne."),
    "droits-humains": ("Bevordering van mensenrechten", "Bewustwording over de bescherming van de rechten van kinderen, vrouwen en jongeren."),
    "fleaux-sociaux": ("Aanpak van maatschappelijke knelpunten", "Irreguliere migratie, armoede en andere sociaaleconomische uitdagingen aanpakken."),
    "gouvernance-democratique": ("Versterking van democratisch bestuur", "Burgerschapsvorming en bewustwording rond goed bestuur."),
}
OBJECTIVES_NL = {
    "01": ("Landbouwproductie en veeteelt", "Bijdragen aan de verbetering van de productiefactoren in landbouw en veeteelt."),
    "02": ("Klimaat en milieu", "Klimaatverandering tegengaan, het milieu beschermen en de verspreiding van plastic afval terugdringen."),
    "03": ("Sociale basisvoorzieningen", "De toegang tot gezondheidszorg, onderwijs, water, hygiëne en sanitatie verbeteren."),
    "04": ("Mensenrechten", "Mensenrechten bevorderen, in het bijzonder die van kinderen, vrouwen en jongeren."),
    "05": ("Maatschappelijke knelpunten", "Irreguliere migratie en andere grote maatschappelijke uitdagingen aanpakken."),
    "06": ("Democratisch bestuur", "Democratisch bestuur versterken via educatie en bewustwording."),
}
DRIVERS_NL = {
    "Transparency": ("Transparantie", "Duidelijk, verantwoordelijk en toegankelijk beheer van middelen, projecten en beslissingen."),
    "Accountability": ("Verantwoording", "Principes van verantwoordelijkheid tegenover gemeenschappen en partners."),
    "Social innovation": ("Sociale innovatie", "Aanpakken die aansluiten bij de lokale realiteit voor blijvende impact."),
    "Community engagement": ("Betrokkenheid van gemeenschappen", "Gemobiliseerde gemeenschappen die deelnemen aan elke fase van de projecten."),
}
VALUES_NL = {
    "Sustainability": ("Duurzaamheid", "Langetermijnacties ondernemen die natuurlijke hulpbronnen behouden en levensvatbare ontwikkeling voor toekomstige generaties bevorderen."),
    "Inclusion": ("Inclusie", "Actieve deelname en versterking van alle bevolkingsgroepen bevorderen, vooral de meest kwetsbaren."),
    "Transparency": ("Transparantie", "Zorgen voor een duidelijk, verantwoordelijk en toegankelijk beheer van middelen, projecten en beslissingen."),
    "Responsibility": ("Verantwoordelijkheid", "Concrete initiatieven uitvoeren die de levensomstandigheden verbeteren, met respect voor milieu en ethiek."),
    "Solidarity": ("Solidariteit", "Samenwerking en onderlinge steun tussen gemeenschappen versterken bij sociale, ecologische en economische uitdagingen."),
}
WHY_NL = {
    "Genuine local roots": ("Echte lokale verankering", "Aanwezig in gemeenten en regio’s door heel Mali, dicht bij de gemeenschappen."),
    "Participatory governance": ("Participatief bestuur", "Gemeenschappen zijn actieve deelnemers, geen passieve ontvangers, bij elke interventie."),
    "A multisectoral approach": ("Een multisectorale aanpak", "Landbouw, milieu, sociale voorzieningen, mensenrechten en bestuur in samenhang uitgevoerd."),
    "Engaged youth and women": ("Betrokken jongeren en vrouwen", "Inclusie, gendergelijkheid en burgerparticipatie staan centraal in ons werk."),
    "Transparency and accountability": ("Transparantie en verantwoording", "Helder beheer van middelen, projecten en beslissingen."),
    "A recognized legal framework": ("Een erkend juridisch kader", "Een apolitieke, seculiere vereniging zonder winstoogmerk."),
}
FIELD_NL = {
    "jardin-maraicher": ("Sla- en uienbedden in een moestuin in Mali", "Moestuin en agro-ecologie in Mali"),
    "cultures-maraicheres": ("Groene groentegewassen in een tuin in Mali", "Groenteteelt op het veld"),
    "arrosage-jardin-communautaire": ("Vrouwen geven water aan de bedden van een gemeenschapstuin in Mali", "Water geven in een gemeenschapstuin"),
    "point-eau-jardin": ("Een vrouw vult een emmer bij een waterpunt naast een tuin in Mali", "Toegang tot water voor groenteteelt"),
    "jeunes-arbres": ("Jonge bomen geplant in een tuin in Mali", "Jonge bomen en herbebossing"),
    "preparation-plants": ("Vrouwen bereiden jonge zaailingen voor in potten", "Zaailingen voorbereiden voor de kwekerij"),
    "plantation-jeune-plant": ("Een man plant een jonge zaailing op een veld", "Een jonge zaailing planten"),
    "travaux-champ-communautaire": ("Leden van de gemeenschap werken samen op een veld", "Gemeenschappelijk veldwerk"),
}
IMPACT_KPIS_NL = [
    ("800+", "Vrijwilligers door heel Mali", "Landelijk vrijwilligersnetwerk"),
    ("60+", "Aangesloten organisaties", "Observatorium voor biodiversiteit"),
    ("20 ha", "Hectare ingericht", "19 ha herbebossing · 1 ha groenteteelt (Diéma)"),
    ("7.000", "Bomen geplant", "11 inheemse soorten, Diéma"),
    ("2", "Waterputten met tappunten", "Toegang tot water, Diéma (Gomitradougou)"),
    ("59", "Mensen opgeleid", "41 vrouwen · 16 mannen · 2 inst."),
]
DIEMA_SPECIES_NL = {
    "Henna": "Henna",
    "Tamarind": "Tamarinde",
}


AREAS_ES = {
    "agriculture-elevage": ("Desarrollo agrícola y ganadero", "Mejora de las técnicas agrícolas para fortalecer la seguridad alimentaria."),
    "environnement-climat": ("Medio ambiente y cambio climático", "Lucha contra el cambio climático, protección de los ecosistemas y gestión sostenible de los recursos naturales."),
    "services-sociaux": ("Acceso a servicios sociales básicos", "Mejora del acceso al agua potable, el saneamiento y la higiene."),
    "droits-humains": ("Promoción de los derechos humanos", "Sensibilización sobre la protección de los derechos de la infancia, las mujeres y los jóvenes."),
    "fleaux-sociaux": ("Lucha contra los problemas sociales", "Lucha contra la migración irregular, la pobreza y otros desafíos socioeconómicos."),
    "gouvernance-democratique": ("Fortalecimiento de la gobernanza democrática", "Educación cívica y sensibilización sobre la buena gobernanza."),
}
OBJECTIVES_ES = {
    "01": ("Producción agrícola y ganadera", "Contribuir a mejorar los factores de producción agrícola y ganadera."),
    "02": ("Clima y medio ambiente", "Luchar contra el cambio climático, proteger el medio ambiente y reducir la proliferación de residuos plásticos."),
    "03": ("Servicios sociales básicos", "Mejorar el acceso a la salud, la educación, el agua, la higiene y el saneamiento."),
    "04": ("Derechos humanos", "Promover los derechos humanos, en particular los de la infancia, las mujeres y los jóvenes."),
    "05": ("Problemas sociales", "Luchar contra la migración irregular y otros grandes desafíos que debilitan a la sociedad."),
    "06": ("Gobernanza democrática", "Fortalecer la gobernanza democrática mediante acciones educativas y de sensibilización."),
}
DRIVERS_ES = {
    "Transparency": ("Transparencia", "Gestión clara, responsable y accesible de los recursos, los proyectos y las decisiones."),
    "Accountability": ("Rendición de cuentas", "Principios de responsabilidad ante las comunidades y los socios."),
    "Social innovation": ("Innovación social", "Enfoques adaptados a las realidades locales para lograr un impacto duradero."),
    "Community engagement": ("Compromiso comunitario", "Comunidades movilizadas y participantes en cada etapa de los proyectos."),
}
VALUES_ES = {
    "Sustainability": ("Sostenibilidad", "Impulsar acciones a largo plazo que preserven los recursos naturales y promuevan un desarrollo viable para las generaciones futuras."),
    "Inclusion": ("Inclusión", "Promover la participación activa y el empoderamiento de toda la población, especialmente de los grupos más vulnerables."),
    "Transparency": ("Transparencia", "Garantizar una gestión clara, responsable y accesible de los recursos, los proyectos y las decisiones."),
    "Responsibility": ("Responsabilidad", "Llevar a cabo iniciativas concretas que mejoren las condiciones de vida, respetando el medio ambiente y la ética."),
    "Solidarity": ("Solidaridad", "Reforzar la cooperación y el apoyo mutuo entre comunidades ante los desafíos sociales, ambientales y económicos."),
}
WHY_ES = {
    "Genuine local roots": ("Arraigo local real", "Presencia en localidades y regiones de todo Malí, cerca de las comunidades."),
    "Participatory governance": ("Gobernanza participativa", "Las comunidades son participantes activas, no beneficiarias pasivas, en cada intervención."),
    "A multisectoral approach": ("Un enfoque multisectorial", "Agricultura, medio ambiente, servicios sociales, derechos humanos y gobernanza articulados de forma conjunta."),
    "Engaged youth and women": ("Jóvenes y mujeres comprometidos", "Inclusión, igualdad de género y participación ciudadana en el centro de nuestra acción."),
    "Transparency and accountability": ("Transparencia y rendición de cuentas", "Gestión clara de los recursos, los proyectos y las decisiones."),
    "A recognized legal framework": ("Un marco legal reconocido", "Una asociación apolítica, laica y sin ánimo de lucro."),
}
FIELD_ES = {
    "jardin-maraicher": ("Bancales de lechugas y cebollas en un huerto en Malí", "Huerto y agroecología en Malí"),
    "cultures-maraicheres": ("Cultivos hortícolas verdes en un huerto en Malí", "Cultivos hortícolas en campo abierto"),
    "arrosage-jardin-communautaire": ("Mujeres regando los bancales de un huerto comunitario en Malí", "Riego de un huerto comunitario"),
    "point-eau-jardin": ("Una mujer llena un cubo en un punto de agua junto a un huerto en Malí", "Acceso al agua para la horticultura"),
    "jeunes-arbres": ("Árboles jóvenes plantados en un huerto en Malí", "Árboles jóvenes y reforestación"),
    "preparation-plants": ("Mujeres preparando plántulas jóvenes en macetas", "Preparación de plántulas en vivero"),
    "plantation-jeune-plant": ("Un hombre planta una plántula joven en un campo", "Plantación de una plántula joven"),
    "travaux-champ-communautaire": ("Miembros de la comunidad trabajando juntos en un campo", "Trabajo comunitario sobre el terreno"),
}
IMPACT_KPIS_ES = [
    ("800+", "Voluntarios en todo Malí", "Red nacional de voluntariado"),
    ("60+", "Organizaciones miembro", "Observatorio de la Biodiversidad"),
    ("20 ha", "Hectáreas acondicionadas", "19 ha de reforestación · 1 ha de huerta (Diéma)"),
    ("7.000", "Árboles plantados", "11 especies locales, Diéma"),
    ("2", "Pozos con fuentes de agua", "Acceso al agua, Diéma (Gomitradougou)"),
    ("59", "Personas formadas", "41 mujeres · 16 hombres · 2 inst."),
]
DIEMA_SPECIES_ES = {
    "Henna": "Henna",
    "Tamarind": "Tamarindo",
}

def bullets(lang, fr, en):
    items = fr if lang == "fr" else en
    return "<ul class=\"bullets\">" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def focus_cards(lang):
    out = []
    for i, (ic, anchor, fr, en, bfr, ben) in enumerate(AREAS, 1):
        nl_t, nl_p = AREAS_NL[anchor]
        es_t, es_p = AREAS_ES[anchor]
        first = L(lang, bfr[0], ben[0], nl_p, es_p)
        out.append(f'''<article class="card"><span class="num" aria-hidden="true">0{i}</span><div class="icon">{icon(ic)}</div><h3><a href="{href("programmes", lang, lang)}#{anchor}">{L(lang, fr, en, nl_t, es_t)}</a></h3><p>{first}</p></article>''')
    return '<div class="cards">' + "".join(out) + "</div>"

def page_hero(kicker, h1, p):
    return f'''<section class="page-hero"><div class="wrap"><p class="kicker">{kicker}</p><h1>{h1}</h1><p>{p}</p></div></section>'''

def cta_band(lang):
    t = T[lang]
    h = L(lang, "Ensemble, pour un développement durable au Mali", "Together, for sustainable development in Mali", "Samen voor duurzame ontwikkeling in Mali", "Juntos por un desarrollo sostenible en Malí")
    p = L(lang, "Partenaires, entreprises et personnes engagées : construisons avec les communautés.",
          "Partners, companies and committed individuals: let’s build with communities.",
          "Partners, bedrijven en betrokken mensen: laten we samen bouwen met de gemeenschappen.",
          "Socios, empresas y personas comprometidas: construyamos junto con las comunidades.")
    return f'''<section class="cta"><div class="wrap"><div><h2>{h}</h2><p>{p}</p><p class="email-plain">{L(lang,"Écrivez-nous :","Email us:","Mail ons:","Escríbenos:")} <a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p></div><div class="actions" style="margin:0"><a class="btn btn-light" href="mailto:{EMAIL}?subject={t["subj_partner"]}">{L(lang,"Devenir partenaire","Become a partner","Word partner","Hacerse socio")}</a><a class="btn btn-ghost-light" href="{href("support", lang, lang)}">{L(lang,"Nous soutenir","Support us","Steun ons (EN)","Apoyarnos (EN)")}</a></div></div></section>'''

def photo_figure(lang, src, w, h, alt, caption, portrait=False):
    cls = "shot portrait" if portrait else "shot"
    return f'''<figure class="{cls}"><img src="{asset(src, lang)}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{caption}</figcaption></figure>'''

# Real field photos (visually checked: outdoor / community / garden scenes, no documents).
FIELD = [
 ("jardin-maraicher", 625, 625,
  "Planches de laitues et d’oignons dans un jardin maraîcher au Mali", "Lettuce and onion beds in a market garden in Mali",
  "Jardin maraîcher et agroécologie au Mali", "Market garden and agroecology in Mali"),
 ("cultures-maraicheres", 625, 625,
  "Cultures maraîchères verdoyantes dans un jardin au Mali", "Lush vegetable crops in a garden in Mali",
  "Cultures maraîchères en plein champ", "Vegetable crops grown in the field"),
 ("arrosage-jardin-communautaire", 625, 625,
  "Des femmes arrosent les planches d’un jardin communautaire au Mali", "Women watering the beds of a community garden in Mali",
  "Arrosage d’un jardin communautaire", "Watering a community garden"),
 ("point-eau-jardin", 625, 625,
  "Une femme remplit un seau à un point d’eau près d’un jardin au Mali", "A woman filling a bucket at a water point beside a garden in Mali",
  "Accès à l’eau pour le maraîchage", "Access to water for market gardening"),
 ("jeunes-arbres", 625, 625,
  "Jeunes arbres plantés dans un jardin au Mali", "Young trees planted in a garden in Mali",
  "Jeunes arbres et reboisement", "Young trees and reforestation"),
 ("preparation-plants", 471, 352,
  "Des femmes préparent de jeunes plants en pots", "Women preparing young seedlings in pots",
  "Préparation de plants en pépinière", "Preparing seedlings for the nursery"),
 ("plantation-jeune-plant", 434, 578,
  "Un homme met en terre un jeune plant dans un champ", "A man planting a young seedling in a field",
  "Plantation d’un jeune plant", "Planting a young seedling"),
 ("travaux-champ-communautaire", 649, 487,
  "Des membres de la communauté travaillent ensemble dans un champ", "Community members working together in a field",
  "Travaux communautaires de terrain", "Community field work"),
]
FIELD_BY = {f[0]: f for f in FIELD}

def field_figure(lang, key):
    _, w, h, alt_fr, alt_en, cap_fr, cap_en = FIELD_BY[key]
    alt_nl, cap_nl = FIELD_NL[key]
    alt_es, cap_es = FIELD_ES[key]
    return (f'<figure class="shot field"><img src="{asset("assets/img/field/" + key + ".jpg", lang)}" width="{w}" height="{h}" '
            f'alt="{L(lang, alt_fr, alt_en, alt_nl, alt_es)}" loading="lazy" decoding="async"><figcaption>{L(lang, cap_fr, cap_en, cap_nl, cap_es)}</figcaption></figure>')

def field_grid(lang, keys, cls="field-grid"):
    return f'<div class="{cls}">' + "".join(field_figure(lang, k) for k in keys) + "</div>"


# Round 8: Verified Impact KPIs, SVG charts, and accurate inline SVG Map of Mali
IMPACT_KPIS = [
    ("800+", "800+",
     "Bénévoles à travers le Mali", "Volunteers across Mali",
     "Mobilisation citoyenne nationale", "Nationwide volunteer network"),
    ("60+", "60+",
     "Organisations membres", "Member organizations",
     "Observatoire de la biodiversité", "Biodiversity Observatory"),
    ("20 ha", "20 ha",
     "Hectares aménagés", "Hectares developed",
     "19 ha reboisement · 1 ha maraîchage (Diéma)", "19 ha reforestation · 1 ha market gardening (Diéma)"),
    ("7 000", "7,000",
     "Arbres plantés", "Trees planted",
     "11 espèces locales, Diéma", "11 local species, Diéma"),
    ("2", "2",
     "Forages équipés de bornes-fontaines", "Boreholes with water standpipes",
     "Accès à l’eau, Diéma (Gomitradougou)", "Access to water, Diéma (Gomitradougou)"),
    ("59", "59",
     "Personnes formées", "People trained",
     "41 femmes · 16 hommes · 2 inst.", "41 women · 16 men · 2 inst."),
]

DIEMA_SPECIES = [
    ("Henné", "Henna", 1000, False),
    ("Acacia seyal", "Acacia seyal", 1000, True),
    ("Moringa", "Moringa", 1000, False),
    ("Baobab", "Baobab", 1000, False),
    ("Acacia albida", "Acacia albida", 775, True),
    ("Acacia nilotica", "Acacia nilotica", 775, True),
    ("Parkia biglobosa (Néré)", "Parkia biglobosa", 675, True),
    ("Balanites", "Balanites", 675, True),
    ("Tamarinier", "Tamarind", 200, False),
    ("Neem", "Neem", 200, False),
    ("Ziziphus", "Ziziphus", 200, True),
]

# Projected from real Mali geographic border coordinates (lon/lat, cos(17.5°) scaling) into 640x520
MALI_PATH = "M115,342.5 L124.6,337 L129.4,319.4 L138.5,318.7 L158.5,327 L174.6,321.1 L185.6,323.1 L189.9,316.4 L304.6,316 L311,295 L306,291.3 L292.2,161.9 L278.4,32.5 L322.2,32 L418.6,97.4 L515,162.8 L521.8,176.8 L539.6,185.4 L552.9,190.3 L553.2,209.4 L584.9,206.4 L585,275.5 L569.4,295.5 L566.9,314 L541.5,318.7 L502.5,321.3 L492,332 L473.6,333.1 L455.3,333.3 L448.2,327.5 L432.4,331.8 L405.7,344.2 L400.3,353.6 L378.1,367 L374.2,374.7 L362.2,380.9 L348.4,376.8 L340.6,384.1 L336.4,404.7 L313.7,429.5 L314.3,439.7 L306.5,452.4 L308.4,469.8 L296.6,474.2 L290,478 L285.5,465.2 L277.3,468.6 L272.4,468 L267.1,476.7 L245,476.5 L237.1,472 L233.4,474.7 L224.6,466.1 L226.2,457.2 L222.6,453.7 L216.5,456.6 L217.6,446.9 L223.5,439.1 L211.8,426.6 L208.4,418.3 L202,411.7 L196.3,410.9 L189.4,415.1 L180.2,419.1 L172.3,425.6 L160.1,423.2 L152.2,415.6 L147.4,414.6 L140,418.6 L135.4,418.7 L133.8,407.7 L135.1,398.3 L132.6,386.7 L121.9,378.3 L116.3,361.2 L115,342.5 Z"

def impact_kpi_cards(lang, compact=False):
    cards = []
    for idx, (n_fr, n_en, l_fr, l_en, s_fr, s_en) in enumerate(IMPACT_KPIS):
        n_nl, l_nl, s_nl = IMPACT_KPIS_NL[idx]
        n_es, l_es, s_es = IMPACT_KPIS_ES[idx]
        num = L(lang, n_fr, n_en, n_nl, n_es)
        lbl = L(lang, l_fr, l_en, l_nl, l_es)
        sub = L(lang, s_fr, s_en, s_nl, s_es)
        if compact:
            cards.append(f'<div class="kpi-tile"><span class="kpi-num">{num}</span><span class="kpi-label">{lbl}</span><span class="kpi-sub">{sub}</span></div>')
        else:
            cards.append(f'<article class="kpi-card"><p class="kpi-num">{num}</p><h3 class="kpi-label">{lbl}</h3><p class="kpi-sub">{sub}</p></article>')
    cls = "kpi-strip-grid" if compact else "kpi-grid"
    return f'<div class="{cls}">{"".join(cards)}</div>'

def species_bar_svg(lang):
    title_id = "species-chart-title"
    title_txt = L(lang, "Répartition des 7 000 arbres plantés par espèce à Diéma (Gomitradougou)",
                  "Distribution of 7,000 trees planted by species in Diéma (Gomitradougou)",
                  "Verdeling van de 7.000 geplante bomen per soort in Diéma (Gomitradougou)",
                  "Distribución de los 7.000 árboles plantados por especie en Diéma (Gomitradougou)")
    rows = []
    row_h = 33
    top_pad = 14
    label_x = 166
    bar_x = 174
    bar_max_w = 248
    max_val = 1000
    for i, (fr, en, val, is_sci) in enumerate(DIEMA_SPECIES):
        y = top_pad + i * row_h
        w = round((val / max_val) * bar_max_w, 1)
        lbl = L(lang, fr, en, DIEMA_SPECIES_NL.get(en, en), DIEMA_SPECIES_ES.get(en, en))
        val_str = f"{val:,}".replace(",", " ") if lang == "fr" else (f"{val:,}".replace(",", ".") if lang in ("nl", "es") else f"{val:,}")
        fill = "#2E7D3A" if val >= 1000 else ("#3d8f4a" if val >= 675 else "#2A6F8F")
        font_style = ' font-style="italic"' if is_sci and "(" not in lbl else ""
        rows.append(
            f'<g class="bar-row">'
            f'<text x="{label_x}" y="{y + 16}" text-anchor="end" class="svg-label"{font_style}>{lbl}</text>'
            f'<rect x="{bar_x}" y="{y + 3}" width="{bar_max_w}" height="18" rx="9" fill="#e5f2e7"/>'
            f'<rect x="{bar_x}" y="{y + 3}" width="{w}" height="18" rx="9" fill="{fill}"/>'
            f'<text x="{bar_x + bar_max_w + 8}" y="{y + 16}" text-anchor="start" class="svg-val">{val_str}</text>'
            f'</g>'
        )
    h = top_pad + len(DIEMA_SPECIES) * row_h + 10
    return (
        f'<svg class="impact-svg bar-svg" viewBox="0 0 476 {h}" role="img" aria-labelledby="{title_id}">'
        f'<title id="{title_id}">{title_txt}</title>'
        f'{"".join(rows)}'
        f'</svg>'
    )

def training_donut_svg(lang):
    title_id = "training-donut-title"
    title_txt = L(lang, "Répartition des 59 participants formés à Gomitradougou (mars 2026)",
                  "Breakdown of 59 training participants in Gomitradougou (March 2026)",
                  "Verdeling van de 59 deelnemers aan de opleiding in Gomitradougou (maart 2026)",
                  "Distribución de las 59 personas formadas en Gomitradougou (marzo de 2026)")
    r = 80
    circ = 2 * 3.1415926535 * r  # 502.655
    segs = [
        (41, "#2E7D3A", L(lang, "Femmes", "Women", "Vrouwen", "Mujeres"), L(lang, "69,5 %", "69.5%", "69,5%", "69,5 %")),
        (16, "#E87722", L(lang, "Hommes", "Men", "Mannen", "Hombres"), L(lang, "27,1 %", "27.1%", "27,1%", "27,1 %")),
        (2,  "#2A6F8F", L(lang, "Représentants institutionnels", "Institutional representatives", "Institutionele vertegenwoordigers", "Representantes institucionales"), L(lang, "3,4 %", "3.4%", "3,4%", "3,4 %")),
    ]
    total = 59
    offset = 0.0
    circles = []
    legend_items = []
    for count, color, lbl, pct in segs:
        seg_len = (count / total) * circ
        gap = 3.0
        draw_len = max(2.0, seg_len - gap)
        circles.append(
            f'<circle cx="120" cy="120" r="{r}" fill="none" stroke="{color}" stroke-width="28" '
            f'stroke-dasharray="{draw_len:.2f} {circ - draw_len:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'transform="rotate(-90 120 120)"/>'
        )
        offset += seg_len
        legend_items.append(
            f'<li><span class="leg-dot" style="background:{color}" aria-hidden="true"></span>'
            f'<span class="leg-name">{lbl}</span>'
            f'<span class="leg-val"><strong>{count}</strong> <span>({pct})</span></span></li>'
        )
    center_sub = L(lang, "participants", "trained", "opgeleid", "formadas")
    svg = (
        f'<svg class="impact-svg donut-svg" viewBox="0 0 240 240" role="img" aria-labelledby="{title_id}">'
        f'<title id="{title_id}">{title_txt}</title>'
        f'<circle cx="120" cy="120" r="{r}" fill="none" stroke="#eef4ef" stroke-width="28"/>'
        f'{"".join(circles)}'
        f'<text x="120" y="116" text-anchor="middle" class="donut-total">59</text>'
        f'<text x="120" y="138" text-anchor="middle" class="donut-sub">{center_sub}</text>'
        f'</svg>'
    )
    legend = f'<ul class="donut-legend">{"".join(legend_items)}</ul>'
    return f'<div class="donut-wrap">{svg}{legend}</div>'

def mali_map_svg(lang):
    title_id = "mali-map-title"
    title_txt = L(
        lang,
        "Carte des zones d’intervention de GARDD-MALI au Mali (11 régions et District de Bamako, découpage administratif 2023)",
        "Map of GARDD-MALI areas of intervention in Mali (11 regions and Bamako District, 2023 administrative division)",
        "Kaart van de werkgebieden van GARDD-MALI in Mali (11 regio’s en District Bamako, bestuurlijke indeling 2023)",
        "Mapa de las zonas de intervención de GARDD-MALI en Malí (11 regiones y Distrito de Bamako, división administrativa de 2023)",
    )
    l_diema = L(lang, "Site de Gomitradougou", "Gomitradougou site", "Locatie Gomitradougou", "Sitio de Gomitradougou")
    l_bamako = L(lang, "Bureau de coordination", "Coordination office", "Coördinatiekantoor", "Oficina de coordinación")
    l_sikasso = L(lang, "Siège social", "Head office", "Hoofdkantoor", "Sede social")
    l_timbuktu = L(lang, "Tombouctou", "Timbuktu", "Timboektoe", "Tombuctú")

    # All 16 locations projected with exact cos(17.5°) lon/lat transform onto 640x520 MALI_PATH
    # (kind, x, y, fr_title, en_title)
    area_markers = [
        (249.0, 438.4, "Bougouni (Région de Bougouni)", "Bougouni (Bougouni Region)", "Bougouni (Regio Bougouni)", "Bougouni (Región de Bougouni)"),
        (265.9, 448.2, "Cercle de Kolondiéba (Région de Bougouni)", "Kolondiéba Cercle (Bougouni Region)", "Cercle Kolondiéba (Regio Bougouni)", "Círculo de Kolondiéba (Región de Bougouni)"),
        (306.7, 409.2, "Koutiala (Région de Koutiala)", "Koutiala (Koutiala Region)", "Koutiala (Regio Koutiala)", "Koutiala (Región de Koutiala)"),
        (191.6, 389.9, "Kita (Région de Kita)", "Kita (Kita Region)", "Kita (Regio Kita)", "Kita (Región de Kita)"),
        (246.8, 395.1, "Koulikoro (Région de Koulikoro)", "Koulikoro (Koulikoro Region)", "Koulikoro (Regio Koulikoro)", "Koulikoro (Región de Koulikoro)"),
        (283.8, 378.0, "Ségou (Région de Ségou)", "Ségou (Ségou Region)", "Ségou (Regio Ségou)", "Ségou (Región de Ségou)"),
        (309.8, 362.1, "Cercle de Macina / Ké-Macina (Région de Ségou)", "Macina Cercle / Ké-Macina (Ségou Region)", "Cercle Macina / Ké-Macina (Regio Ségou)", "Círculo de Macina / Ké-Macina (Región de Ségou)"),
        (343.3, 346.5, "Mopti (Région de Mopti)", "Mopti (Mopti Region)", "Mopti (Regio Mopti)", "Mopti (Región de Mopti)"),
        (359.7, 350.5, "Bandiagara (Région de Bandiagara)", "Bandiagara (Bandiagara Region)", "Bandiagara (Regio Bandiagara)", "Bandiagara (Región de Bandiagara)"),
        (377.0, 278.0, "Tombouctou (Région de Tombouctou)", "Timbuktu (Timbuktu Region)", "Timboektoe (Regio Timboektoe)", "Tombuctú (Región de Tombuctú)"),
        (348.8, 303.1, "Cercle de Niafunké (Région de Tombouctou)", "Niafunké Cercle (Timbuktu Region)", "Cercle Niafunké (Regio Timboektoe)", "Círculo de Niafunké (Región de Tombuctú)"),
        (461.5, 293.0, "Gao (Région de Gao)", "Gao (Gao Region)", "Gao (Regio Gao)", "Gao (Región de Gao)"),
        (477.2, 311.2, "Cercle d’Ansongo (Région de Gao)", "Ansongo Cercle (Gao Region)", "Cercle Ansongo (Regio Gao)", "Círculo de Ansongo (Región de Gao)"),
    ]
    area_svg = "\n".join(
        f'    <g class="map-dot"><title>{L(lang, fr_t, en_t, nl_t, es_t)}</title>'
        f'<circle cx="{x}" cy="{y}" r="5.2" fill="#2E7D3A" stroke="#ffffff" stroke-width="1.8"/></g>'
        for x, y, fr_t, en_t, nl_t, es_t in area_markers
    )

    svg = f'''<svg class="impact-svg mali-svg" viewBox="0 0 640 520" role="img" aria-labelledby="{title_id}">
  <title id="{title_id}">{title_txt}</title>
  <rect x="0" y="0" width="640" height="520" rx="14" fill="#f7faf7"/>
  <!-- Subtle compass rose -->
  <g transform="translate(596, 46)" aria-hidden="true">
    <circle cx="0" cy="0" r="16" fill="#ffffff" stroke="#dce6dd" stroke-width="1.2"/>
    <path d="M0,-11 L3.5,2 L0,-1 L-3.5,2 Z" fill="#1b5428"/>
    <text x="0" y="12" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="#4d5850">N</text>
  </g>
  <!-- Accurate Mali silhouette -->
  <path d="{MALI_PATH}" fill="#e5f2e7" stroke="#2E7D3A" stroke-width="2.2" stroke-linejoin="round"/>
  <text x="415" y="210" text-anchor="middle" class="map-country" aria-hidden="true">MALI</text>

  <!-- Subtle leader lines for collision-free labels -->
  <g fill="none" stroke="#4d5850" stroke-width="1.25" stroke-dasharray="3 2.5" opacity="0.82">
    <path d="M200.4,335 L200.4,298"/>
    <path d="M186,389.9 L114,389.9"/>
    <path d="M229,406 L154,448 L146,448"/>
    <path d="M244,390 L238,374"/>
    <path d="M246,444 L222,494 L214,494"/>
    <path d="M307,446 L354,468 L362,468"/>
    <path d="M313,409.2 L368,409.2"/>
    <path d="M283.8,372 L279,348"/>
    <path d="M348,342 L368,325"/>
    <path d="M365,351.5 L402,358"/>
  </g>

  <!-- Intervention area markers (green circles) -->
  <g class="map-marker-areas">
{area_svg}
  </g>

  <!-- Documented project site marker (orange) -->
  <g class="map-marker-site">
    <title>{L(lang, "Cercle de Diéma — Site de Gomitradougou (Région de Nioro)", "Diéma Cercle — Gomitradougou site (Nioro Region)", "Cercle Diéma — Locatie Gomitradougou (Regio Nioro)", "Círculo de Diéma — Sitio de Gomitradougou (Región de Nioro)")}</title>
    <circle cx="200.4" cy="345.0" r="11" fill="#E87722" opacity="0.24"/>
    <circle cx="200.4" cy="345.0" r="6" fill="#E87722" stroke="#ffffff" stroke-width="2"/>
  </g>

  <!-- Office markers (teal squares) -->
  <g class="map-marker-office">
    <g>
      <title>{L(lang, "Bamako — Bureau de coordination (District de Bamako)", "Bamako — Coordination office (Bamako District)", "Bamako — Coördinatiekantoor (District Bamako)", "Bamako — Oficina de coordinación (Distrito de Bamako)")}</title>
      <circle cx="234.1" cy="401.8" r="9.5" fill="#2A6F8F" opacity="0.22"/>
      <rect x="228.8" y="396.5" width="10.6" height="10.6" rx="2.4" fill="#2A6F8F" stroke="#ffffff" stroke-width="1.9"/>
    </g>
    <g>
      <title>{L(lang, "Sikasso — Siège social (Région de Sikasso)", "Sikasso — Head office (Sikasso Region)", "Sikasso — Hoofdkantoor (Regio Sikasso)", "Sikasso — Sede social (Región de Sikasso)")}</title>
      <circle cx="300.9" cy="441.4" r="9.5" fill="#2A6F8F" opacity="0.22"/>
      <rect x="295.6" y="436.1" width="10.6" height="10.6" rx="2.4" fill="#2A6F8F" stroke="#ffffff" stroke-width="1.9"/>
    </g>
  </g>

  <!-- Non-overlapping labels (regional capitals, Bamako & Diéma) -->
  <g class="map-labels">
    <text x="200" y="276" text-anchor="middle" class="map-lbl-title">Diéma</text>
    <text x="200" y="291" text-anchor="middle" class="map-lbl-sub">{l_diema}</text>

    <text x="108" y="394" text-anchor="end" class="map-lbl-city">Kita</text>

    <text x="140" y="445" text-anchor="end" class="map-lbl-title">Bamako</text>
    <text x="140" y="460" text-anchor="end" class="map-lbl-sub">{l_bamako}</text>

    <text x="234" y="369" text-anchor="end" class="map-lbl-city">Koulikoro</text>

    <text x="208" y="498" text-anchor="end" class="map-lbl-city">Bougouni</text>

    <text x="368" y="465" text-anchor="start" class="map-lbl-title">Sikasso</text>
    <text x="368" y="480" text-anchor="start" class="map-lbl-sub">{l_sikasso}</text>

    <text x="374" y="413" text-anchor="start" class="map-lbl-city">Koutiala</text>

    <text x="279" y="342" text-anchor="middle" class="map-lbl-city">Ségou</text>

    <text x="373" y="328" text-anchor="start" class="map-lbl-city">Mopti</text>

    <text x="408" y="362" text-anchor="start" class="map-lbl-city">Bandiagara</text>

    <text x="377" y="264" text-anchor="middle" class="map-lbl-city">{l_timbuktu}</text>

    <text x="471" y="290" text-anchor="start" class="map-lbl-city">Gao</text>
  </g>
</svg>'''

    legend = f'''<div class="map-legend">
  <div class="map-leg-group">
    <p class="map-leg-head"><span class="map-sym map-sym-office" aria-hidden="true"></span>{L(lang, "Bureaux de GARDD-MALI", "GARDD-MALI offices", "Kantoren van GARDD-MALI", "Oficinas de GARDD-MALI")}</p>
    <ul>
      <li><strong>Sikasso</strong> — {L(lang, "Siège social", "Head office", "Hoofdkantoor", "Sede social")}</li>
      <li><strong>Bamako</strong> — {L(lang, "Bureau de coordination", "Coordination office", "Coördinatiekantoor", "Oficina de coordinación")}</li>
    </ul>
  </div>
  <div class="map-leg-group">
    <p class="map-leg-head"><span class="map-sym map-sym-site" aria-hidden="true"></span>{L(lang, "Site de projet documenté", "Documented project site", "Gedocumenteerde projectlocatie", "Sitio de proyecto documentado")}</p>
    <ul>
      <li><strong>Diéma (Gomitradougou)</strong> — {L(lang, "20 ha aménagés (19 ha de reboisement, 1 ha de maraîchage) · 7 000 arbres plantés · 2 forages · 59 personnes formées", "20 ha developed (19 ha reforestation, 1 ha market garden) · 7,000 trees planted · 2 boreholes · 59 people trained", "20 ha ingericht (19 ha herbebossing, 1 ha moestuin) · 7.000 bomen geplant · 2 waterputten · 59 mensen opgeleid", "20 ha acondicionadas (19 ha de reforestación, 1 ha de huerta) · 7.000 árboles plantados · 2 pozos · 59 personas formadas")}</li>
    </ul>
  </div>
  <div class="map-leg-group">
    <p class="map-leg-head"><span class="map-sym map-sym-area" aria-hidden="true"></span>{L(lang, "Zones d’intervention", "Areas of intervention", "Werkgebieden", "Zonas de intervención")}</p>
    <ul>
      <li>{L(lang, "13 autres localités réparties dans 10 régions (voir le tableau complet ci-dessous, groupé selon le découpage administratif 2023).", "13 additional locations across 10 regions (see the full table below, grouped under Mali’s 2023 administrative division).", "13 bijkomende locaties verspreid over 10 regio’s (zie de volledige tabel hieronder, ingedeeld volgens de bestuurlijke indeling van 2023).", "13 localidades adicionales repartidas en 10 regiones (ver la tabla completa más abajo, organizada según la división administrativa de 2023).")}</li>
    </ul>
  </div>
  <p class="map-note">{L(lang, "Seules les localités d’intervention sont recensées pour les nouvelles zones ; les chiffres vérifiés présentés sur cette page concernent exclusivement le site documenté de Gomitradougou (cercle de Diéma).", "Only the intervention locations are listed for the new areas; all verified figures shown on this page apply strictly to the documented Gomitradougou site (Diéma cercle).", "Voor de nieuwe gebieden worden alleen de locaties vermeld; alle geverifieerde cijfers op deze pagina hebben uitsluitend betrekking op de gedocumenteerde locatie Gomitradougou (cercle Diéma).", "Para las nuevas zonas solo se enumeran las localidades; todas las cifras verificadas de esta página corresponden exclusivamente al sitio documentado de Gomitradougou (círculo de Diéma).")}</p>
</div>'''

    # Region -> Cercle table (Mali 2023 administrative division: Bamako District + 11 regions)
    # Set SHOW_COMMUNES_COL = True once GARDD-MALI provides validated commune names.
    SHOW_COMMUNES_COL = False
    rows_data = [
        (
            L(lang, "District de Bamako", "Bamako District", "District Bamako", "Distrito de Bamako"),
            L(lang, 'Bamako <span class="loc-tag loc-tag-office">Bureau de coordination</span>', 'Bamako <span class="loc-tag loc-tag-office">Coordination office</span>', 'Bamako <span class="loc-tag loc-tag-office">Coördinatiekantoor</span>', 'Bamako <span class="loc-tag loc-tag-office">Oficina de coordinación</span>'),
            "",
        ),
        (
            L(lang, "Région de Sikasso", "Sikasso Region", "Regio Sikasso", "Región de Sikasso"),
            L(lang, 'Sikasso <span class="loc-tag loc-tag-office">Siège social</span>', 'Sikasso <span class="loc-tag loc-tag-office">Head office</span>', 'Sikasso <span class="loc-tag loc-tag-office">Hoofdkantoor</span>', 'Sikasso <span class="loc-tag loc-tag-office">Sede social</span>'),
            "",
        ),
        (
            L(lang, "Région de Nioro (Nioro du Sahel)", "Nioro Region (Nioro du Sahel)", "Regio Nioro (Nioro du Sahel)", "Región de Nioro (Nioro du Sahel)"),
            L(lang, 'Cercle de Diéma (Gomitradougou) <span class="loc-tag loc-tag-site">Site documenté</span>', 'Diéma Cercle (Gomitradougou) <span class="loc-tag loc-tag-site">Documented site</span>', 'Cercle Diéma (Gomitradougou) <span class="loc-tag loc-tag-site">Gedocumenteerde locatie</span>', 'Círculo de Diéma (Gomitradougou) <span class="loc-tag loc-tag-site">Sitio documentado</span>'),
            "",
        ),
        (
            L(lang, "Région de Bougouni", "Bougouni Region", "Regio Bougouni", "Región de Bougouni"),
            L(lang, "Bougouni ; Cercle de Kolondiéba", "Bougouni; Kolondiéba Cercle", "Bougouni; Cercle Kolondiéba", "Bougouni; Círculo de Kolondiéba"),
            "",
        ),
        (
            L(lang, "Région de Koutiala", "Koutiala Region", "Regio Koutiala", "Región de Koutiala"),
            L(lang, "Koutiala", "Koutiala", "Koutiala", "Koutiala"),
            "",
        ),
        (
            L(lang, "Région de Kita", "Kita Region", "Regio Kita", "Región de Kita"),
            L(lang, "Kita", "Kita", "Kita", "Kita"),
            "",
        ),
        (
            L(lang, "Région de Koulikoro", "Koulikoro Region", "Regio Koulikoro", "Región de Koulikoro"),
            L(lang, "Koulikoro", "Koulikoro", "Koulikoro", "Koulikoro"),
            "",
        ),
        (
            L(lang, "Région de Ségou", "Ségou Region", "Regio Ségou", "Región de Ségou"),
            L(lang, "Ségou ; Cercle de Macina (Ké-Macina)", "Ségou; Macina Cercle (Ké-Macina)", "Ségou; Cercle Macina (Ké-Macina)", "Ségou; Círculo de Macina (Ké-Macina)"),
            "",
        ),
        (
            L(lang, "Région de Mopti", "Mopti Region", "Regio Mopti", "Región de Mopti"),
            L(lang, "Mopti", "Mopti", "Mopti", "Mopti"),
            "",
        ),
        (
            L(lang, "Région de Bandiagara", "Bandiagara Region", "Regio Bandiagara", "Región de Bandiagara"),
            L(lang, "Bandiagara", "Bandiagara", "Bandiagara", "Bandiagara"),
            "",
        ),
        (
            L(lang, "Région de Tombouctou", "Timbuktu Region", "Regio Timboektoe", "Región de Tombuctú"),
            L(lang, "Tombouctou ; Cercle de Niafunké", "Timbuktu; Niafunké Cercle", "Timboektoe; Cercle Niafunké", "Tombuctú; Círculo de Niafunké"),
            "",
        ),
        (
            L(lang, "Région de Gao", "Gao Region", "Regio Gao", "Región de Gao"),
            L(lang, "Gao ; Cercle d’Ansongo", "Gao; Ansongo Cercle", "Gao; Cercle Ansongo", "Gao; Círculo de Ansongo"),
            "",
        ),
    ]

    th_reg = L(lang, "Région", "Region", "Regio", "Región")
    th_cer = L(lang, "Cercle(s)", "Cercle(s)", "Cercle(s)", "Círculo(s)")
    th_com = L(lang, "Communes", "Communes", "Gemeenten", "Comunas")
    if SHOW_COMMUNES_COL:
        table_cls = "coverage-table"
        thead_cols = f'\n        <th scope="col">{th_reg}</th>\n        <th scope="col">{th_cer}</th>\n        <th scope="col">{th_com}</th>'
        rows_html = "\n".join(
            f'        <tr><th scope="row" data-label="{th_reg}">{reg}</th>'
            f'<td data-label="{th_cer}">{cer}</td>'
            f'<td data-label="{th_com}">{com}</td></tr>'
            for reg, cer, com in rows_data
        )
    else:
        table_cls = "coverage-table coverage-table-2col"
        thead_cols = f'\n        <th scope="col">{th_reg}</th>\n        <th scope="col">{th_cer}</th>'
        rows_html = "\n".join(
            f'        <tr><th scope="row" data-label="{th_reg}">{reg}</th>'
            f'<td data-label="{th_cer}">{cer}</td></tr>'
            for reg, cer, _ in rows_data
        )

    table_html = f'''<div class="coverage-table-wrap">
  <div class="coverage-table-head">
    <h3>{L(lang, "Couverture géographique par région et cercle", "Geographic coverage by region and cercle", "Geografische dekking per regio en cercle", "Cobertura geográfica por región y círculo")}</h3>
    <p>{L(lang, "Classement conforme au découpage administratif de 2023 (District de Bamako et 19 régions).", "Grouped under Mali’s 2023 administrative division (Bamako District and 19 regions).", "Ingedeeld volgens de bestuurlijke indeling van Mali uit 2023 (District Bamako en 19 regio’s).", "Agrupación según la división administrativa de Malí de 2023 (Distrito de Bamako y 19 regiones).")}</p>
  </div>
  <table class="{table_cls}">
    <thead>
      <tr>{thead_cols}
      </tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</div>'''

    return f'<div class="map-layout">{svg}{legend}</div>\n{table_html}'

def home(lang):
    tag = L(lang, "Des communautés actrices de leur développement humain et environnemental durable",
            "Communities driving their own sustainable human and environmental development",
            "Gemeenschappen die zelf richting geven aan hun duurzame menselijke en ecologische ontwikkeling",
            "Comunidades protagonistas de su propio desarrollo humano y ambiental sostenible")
    lead = L(lang,
        "Le Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) est une organisation malienne à but non lucratif, apolitique et laïque, qui travaille avec les communautés dans les localités et les régions à travers le Mali.",
        "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is a Malian non-profit organisation: a non-political, secular association working with communities in localities and regions across Mali.",
        "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is een Malinese non-profitorganisatie: een apolitieke, seculiere vereniging die samenwerkt met gemeenschappen in plaatsen en regio’s door heel Mali.",
        "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) es una organización maliense sin ánimo de lucro: una asociación apolítica y laica que trabaja con las comunidades en localidades y regiones de todo Malí.")
    embassy_alt = L(lang, "Délégation de GARDD-MALI reçue à l’Ambassade des Pays-Bas au Mali",
                    "GARDD-MALI delegation received at the Embassy of the Netherlands in Mali",
                    "Delegatie van GARDD-MALI ontvangen op de Nederlandse ambassade in Mali",
                    "Delegación de GARDD-MALI recibida en la Embajada de los Países Bajos en Malí")
    embassy_cap = L(lang, "Reçu à l’Ambassade des Pays-Bas au Mali, 29 juillet 2026",
                    "Received at the Embassy of the Netherlands in Mali, July 29, 2026",
                    "Ontvangen op de Nederlandse ambassade in Mali, 29 juli 2026",
                    "Recibido en la Embajada de los Países Bajos en Malí, 29 de julio de 2026")
    body = f'''<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow">{L(lang,"Organisation à but non lucratif · Mali","Non-profit organisation · Mali","Non-profitorganisatie · Mali","Organización sin ánimo de lucro · Malí")}</p>
    <h1>{tag}</h1>
    <p class="lead">{lead}</p>
    <div class="actions">
      <a class="btn btn-primary" href="{href("partner", lang, lang)}">{L(lang,"Devenir partenaire","Partner with us","Word partner","Colabora con nosotros")}</a>
      <a class="btn btn-accent" href="{href("support", lang, lang)}">{L(lang,"Nous soutenir","Support us","Steun ons (EN)","Apoyarnos (EN)")}</a>
      <a class="btn btn-ghost" href="{href("programmes", lang, lang)}">{L(lang,"Découvrir nos programmes","Explore our programmes","Ontdek onze programma’s (EN)","Descubrir nuestros programas (EN)")}</a>
    </div>
  </div>
  <div class="hero-art">
    <img class="hero-emblem" src="{asset("assets/img/emblem.png", lang)}" width="256" height="256" alt="">
    <p class="hero-name">GARDD-MALI</p>
    <p class="hero-full">{L(lang,"Groupe Action Recherche pour le Développement Durable au Mali","Action Research Group for Sustainable Development in Mali","Groupe Action Recherche pour le Développement Durable au Mali","Groupe Action Recherche pour le Développement Durable au Mali")}</p>
  </div>
</div></section>
<section class="mission-band"><div class="wrap"><img class="band-emblem" src="{asset("assets/img/emblem.png", lang)}" width="256" height="256" alt=""><p>{L(lang,"Promouvoir le bien-être social et durable des communautés, en leur permettant de satisfaire leurs besoins fondamentaux et d’être pleinement autonomes dans leur développement.",
  "To promote the social and lasting well-being of communities, enabling them to meet their basic needs and be fully self-reliant in their development.",
  "Het bevorderen van het sociale en duurzame welzijn van gemeenschappen, zodat zij in hun basisbehoeften kunnen voorzien en volledig zelfredzaam worden in hun ontwikkeling.",
  "Promover el bienestar social y duradero de las comunidades, permitiéndoles cubrir sus necesidades básicas y ser plenamente autónomas en su desarrollo.")}</p></div></section>
<section class="impact-strip" aria-labelledby="home-impact-h"><div class="wrap">
  <div class="impact-strip-head">
    <div><p class="kicker">{L(lang,"Chiffres clés","Key figures","Kerncijfers","Cifras clave")}</p><h2 id="home-impact-h">{L(lang,"Notre impact sur le terrain","Our impact on the ground","Onze impact op het terrein","Nuestro impacto sobre el terreno")}</h2></div>
    <a class="btn btn-ghost" href="{href("results", lang, lang)}#impact">{L(lang,"Voir le tableau d’impact","See impact dashboard","Bekijk impactoverzicht","Ver el panel de impacto")}</a>
  </div>
  {impact_kpi_cards(lang, compact=True)}
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Nos domaines d’intervention","Our areas of intervention","Onze werkterreinen","Nuestros ámbitos de actuación")}</p><h2>{L(lang,"Six domaines pour agir durablement","Six areas for lasting action","Zes domeinen voor blijvende impact","Seis ámbitos para una acción duradera")}</h2><p>{L(lang,"L’action de GARDD-MALI s’articule autour de six domaines complémentaires.","GARDD-MALI’s work is organised around six complementary areas.","Het werk van GARDD-MALI richt zich op zes elkaar aanvullende domeinen.","El trabajo de GARDD-MALI se organiza en torno a seis ámbitos complementarios.")}</p></div>
  {focus_cards(lang)}
</div></section>
<section class="section section-alt"><div class="wrap split highlight">
  <div class="prose"><p class="kicker">{L(lang,"Engagement international","International engagement","Internationale betrokkenheid","Compromiso internacional")}</p><h2>{L(lang,"Reçu à l’Ambassade des Pays-Bas au Mali","Received at the Embassy of the Netherlands in Mali","Ontvangen op de Nederlandse ambassade in Mali","Recibido en la Embajada de los Países Bajos en Malí")}</h2><p>{L(lang,"Le 29 juillet 2026, GARDD-MALI a été reçu à l’Ambassade des Pays-Bas au Mali.","On July 29, 2026, GARDD-MALI was received at the Embassy of the Netherlands in Mali.","Op 29 juli 2026 werd GARDD-MALI ontvangen op de Nederlandse ambassade in Mali.","El 29 de julio de 2026, GARDD-MALI fue recibido en la Embajada de los Países Bajos en Malí.")}</p><a class="btn btn-ghost" href="{href("results", lang, lang)}">{L(lang,"Voir les résultats","See the results","Bekijk de resultaten","Ver los resultados")}</a></div>
  {photo_figure(lang, "assets/img/ambassade-pays-bas-2026.jpg", 1200, 900, embassy_alt, embassy_cap)}
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head section-head-row"><div><p class="kicker">{L(lang,"Sur le terrain","In the field","In het veld","Sobre el terreno")}</p><h2>{L(lang,"GARDD-MALI en action auprès des communautés","GARDD-MALI working alongside communities","GARDD-MALI actief naast de gemeenschappen","GARDD-MALI en acción junto a las comunidades")}</h2><p>{L(lang,"Jardins maraîchers, préparation de plants, plantation d’arbres et travaux communautaires : quelques images de nos activités de terrain au Mali.","Market gardens, seedling preparation, tree planting and community work: a few images of our field activities in Mali.","Moestuinen, zaailingenkwekerijen, bomen planten en gemeenschapswerk: enkele beelden van onze veldactiviteiten in Mali.","Huertos comunitarios, preparación de plántulas, plantación de árboles y trabajo comunitario: algunas imágenes de nuestras actividades sobre el terreno en Malí.")}</p></div><a class="btn btn-ghost" href="{href("results", lang, lang)}">{L(lang,"Voir toutes les photos","See all photos","Bekijk alle foto’s","Ver todas las fotos")}</a></div>
  {field_grid(lang, ["jardin-maraicher", "arrosage-jardin-communautaire", "jeunes-arbres", "preparation-plants"])}
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Dernière publication","Latest publication","Laatste publicatie","Última publicación")}</p><h2>{L(lang,"Analyses &amp; tribunes","Analyses &amp; opinion","Analyses &amp; opinie","Análisis y opinión")}</h2></div>
  <article class="pub-card pub-published pub-teaser pub-with-photo">
    <figure class="pub-photo"><img src="{asset("assets/img/cphia-2026-salif.jpg", lang)}" width="1000" height="1333" loading="lazy" decoding="async" alt="{L(lang, "Salif Kone devant la bannière officielle de l’International CPHIA 2026 et de l’Union africaine", "Salif Kone standing in front of the official International CPHIA 2026 and African Union backdrop", "Salif Kone voor de officiële banner van International CPHIA 2026 en de Afrikaanse Unie", "Salif Kone frente al panel oficial de International CPHIA 2026 y la Unión Africana")}"></figure>
    <div class="pub-body">
    <div class="pub-top"><span class="badge badge-analysis">{L(lang,"Analyses &amp; tribunes","Analyses &amp; opinion","Analyses &amp; opinie","Análisis y opinión")}</span><span class="pill pill-source">{L(lang,"Newsletter ONU Femmes, 2e édition","UN Women Newsletter, 2nd edition","UN Women-nieuwsbrief, 2e editie","Boletín de ONU Mujeres, 2.ª edición")}</span></div>
    <h3>{L(lang,"Du Youth CPHIA à l’action : la jeunesse africaine au cœur de la santé, du climat et de la coopération",
            "From Youth CPHIA to Action: African Youth at the Heart of Health, Climate and Cooperation",
            "Van Youth CPHIA naar actie: Afrikaanse jongeren centraal in gezondheid, klimaat en samenwerking",
            "Del Youth CPHIA a la acción: la juventud africana en el centro de la salud, el clima y la cooperación")}</h3>
    <p class="pub-meta"><span>{L(lang,"Salif Kone, Président de GARDD-MALI","Salif Kone, President of GARDD-MALI","Salif Kone, voorzitter van GARDD-MALI","Salif Kone, presidente de GARDD-MALI")}</span></p>
    <p class="pub-meta pub-date"><time datetime="2026-12-04">{L(lang,"Publié en ligne le 4 décembre 2026 · Newsletter ONU Femmes (2e édition)","Published online 4 December 2026 · UN Women Newsletter (2nd edition)","Online gepubliceerd op 4 december 2026 · UN Women-nieuwsbrief (2e editie)","Publicado en línea el 4 de diciembre de 2026 · Boletín de ONU Mujeres (2.ª edición)")}</time></p>
    <p class="pub-summary">{L(lang,"Un retour sur l’expérience de Salif Kone au CPHIA 2026 et sur l’importance de transformer les connaissances, les discussions et les liens en actions concrètes pour la santé, la résilience climatique et le développement durable à travers l’Afrique.",
      "A reflection on Salif Kone’s experience at CPHIA 2026 and on the importance of turning knowledge, discussions and connections into concrete action for health, climate resilience and sustainable development across Africa.",
      "Een terugblik op de ervaring van Salif Kone tijdens CPHIA 2026 en het belang om kennis, gesprekken en contacten om te zetten in concrete actie voor gezondheid, klimaatbestendigheid en duurzame ontwikkeling in heel Afrika.",
      "Una reflexión sobre la experiencia de Salif Kone en CPHIA 2026 y sobre la importancia de transformar el conocimiento, los debates y los vínculos en acciones concretas para la salud, la resiliencia climática y el desarrollo sostenible en toda África.")}</p>
    <div class="pub-actions"><a class="btn btn-primary" href="http://eepurl.com/rcLTtJhraR" target="_blank" rel="noopener noreferrer">{L(lang,"Lire la publication originale","Read the original publication","Lees de oorspronkelijke publicatie","Leer la publicación original")}</a><a class="btn btn-ghost" href="{href("publications", lang, lang)}">{L(lang,"Toutes les publications","All publications","Alle publicaties (EN)","Todas las publicaciones (EN)")}</a></div>
    </div>
  </article>
</div></section>
{cta_band(lang)}'''
    title = L(lang, FULL_NAME, FULL_NAME + " · Sustainable development in Mali", FULL_NAME + " · Duurzame ontwikkeling in Mali", FULL_NAME + " · Desarrollo sostenible en Malí")
    desc = L(lang,
        "GARDD-MALI, Groupe Action Recherche pour le Développement Durable au Mali : organisation à but non lucratif qui travaille avec les communautés dans les localités et les régions à travers le Mali.",
        "GARDD-MALI — Groupe Action Recherche pour le Développement Durable au Mali: a Malian non-profit organisation working with communities in localities and regions across Mali for sustainable development.",
        "GARDD-MALI — Groupe Action Recherche pour le Développement Durable au Mali: een Malinese non-profitorganisatie die samenwerkt met gemeenschappen door heel Mali voor duurzame ontwikkeling.",
        "GARDD-MALI — Groupe Action Recherche pour le Développement Durable au Mali: organización maliense sin ánimo de lucro que trabaja con comunidades de todo Malí por el desarrollo sostenible.")
    return title, desc, body
def about(lang):
    objectives = "".join(
        f'<article class="obj"><span class="obj-n">{n}</span><div><h3>{L(lang, tf, te, OBJECTIVES_NL[n][0], OBJECTIVES_ES[n][0])}</h3><p>{L(lang, df, de, OBJECTIVES_NL[n][1], OBJECTIVES_ES[n][1])}</p></div></article>'
        for n, tf, te, df, de in OBJECTIVES)
    drivers = "".join(
        f'<article class="mini"><h3>{L(lang, tf, te, DRIVERS_NL[te][0], DRIVERS_ES[te][0])}</h3><p>{L(lang, df, de, DRIVERS_NL[te][1], DRIVERS_ES[te][1])}</p></article>'
        for tf, te, df, de in DRIVERS)
    values = "".join(
        f'<article class="mini"><h3>{L(lang, tf, te, VALUES_NL[te][0], VALUES_ES[te][0])}</h3><p>{L(lang, df, de, VALUES_NL[te][1], VALUES_ES[te][1])}</p></article>'
        for tf, te, df, de in VALUES)
    body = page_hero(L(lang, "À propos", "About", "Over ons", "Nosotros"), L(lang, "Qui sommes-nous ?", "Who we are", "Wie wij zijn", "Quiénes somos"),
        L(lang, "Une organisation malienne à but non lucratif, apolitique et laïque.",
          "A Malian non-profit organisation: a non-political, secular association.",
          "Een Malinese non-profitorganisatie: een apolitieke, seculiere vereniging.",
          "Una organización maliense sin ánimo de lucro: una asociación apolítica y laica.")) + f'''
<section class="identity-logo"><div class="wrap"><figure class="identity-lockup">{lockup(lang)}<figcaption>{LOGO_ALT}</figcaption></figure></div></section>
<section class="section"><div class="wrap split">
  <div class="prose"><p class="kicker">{L(lang,"Notre identité","Our identity","Onze identiteit","Nuestra identidad")}</p><h2>GARDD-MALI</h2>
    <p>{L(lang,"Le Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) est une organisation malienne à but non lucratif. C’est une association apolitique et laïque.",
      "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is a Malian non-profit organisation. It is a non-political, secular association.",
      "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) is een Malinese non-profitorganisatie. Het is een apolitieke en seculiere vereniging.",
      "Groupe Action Recherche pour le Développement Durable au Mali (GARDD-MALI) es una organización maliense sin ánimo de lucro. Es una asociación apolítica y laica.")}</p>
    <p>{L(lang,"GARDD-MALI travaille avec les communautés dans les localités et les régions à travers le Mali.",
      "GARDD-MALI works with communities in localities and regions across Mali.",
      "GARDD-MALI werkt samen met gemeenschappen in plaatsen en regio’s door heel Mali.",
      "GARDD-MALI trabaja con las comunidades en localidades y regiones de todo Malí.")}</p>
    <p class="scope-note">{L(lang,
      f'Zones d’intervention : à travers le Mali — <a href="{href("results", lang, lang)}#carte">voir la carte et les résultats de terrain →</a>',
      f'Where we work: across Mali — <a href="{href("results", lang, lang)}#map">see the map and field results →</a>',
      f'Waar we werken: door heel Mali — <a href="{href("results", lang, lang)}#map">bekijk de kaart en veldresultaten →</a>',
      f'Dónde trabajamos: en todo Malí — <a href="{href("results", lang, lang)}#map">ver el mapa y los resultados sobre el terreno →</a>')}</p>
    <div class="legal-status-box">
      <h3>{L(lang,"Statut juridique","Legal status","Juridische status","Estatus legal")}</h3>
      <p>{L(lang,
        "Association à but non lucratif régie par la loi n° 04-038 du 5 août 2004 · Récépissé d’enregistrement n° 2021-138/PC-Sik (Sikasso) · Fondée le 7 juillet 2021.",
        "Non-profit association under Law No. 04-038 of 5 August 2004 · Registration receipt: No. 2021-138/PC-Sik (Sikasso) · Founded: 7 July 2021.",
        "Vereniging zonder winstoogmerk onder Wet nr. 04-038 van 5 augustus 2004 · Registratiebewijs: nr. 2021-138/PC-Sik (Sikasso) · Opgericht: 7 juli 2021.",
        "Asociación sin ánimo de lucro regida por la Ley n.º 04-038 del 5 de agosto de 2004 · Recibo de registro: n.º 2021-138/PC-Sik (Sikasso) · Fundada el 7 de julio de 2021.")}</p>
    </div>
    <p>{L(lang,"Les communautés sont placées au cœur de chaque intervention, en tant qu’actrices à part entière de leur propre développement.",
      "Communities are at the heart of every intervention, as full-fledged actors in their own development.",
      "Gemeenschappen staan centraal bij elke interventie, als volwaardige actoren van hun eigen ontwikkeling.",
      "Las comunidades están en el centro de cada intervención, como protagonistas plenas de su propio desarrollo.")}</p>
  </div>
  <div class="prose"><p class="kicker">{L(lang,"Ce qui nous caractérise","What defines us","Wat ons kenmerkt","Lo que nos define")}</p><h2>{L(lang,"Ancrage et engagement","Roots and commitment","Verankering en inzet","Arraigo y compromiso")}</h2>
    <ul class="bullets">
      <li>{L(lang,"Un engagement multisectoriel : développement agricole et élevage, environnement et climat, services sociaux de base, droits humains, gouvernance démocratique et lutte contre les fléaux sociaux.",
        "A multisectoral commitment: agricultural and livestock development, environment and climate, basic social services, human rights, democratic governance and the fight against social scourges.",
        "Een multisectorale inzet: landbouw- en veeteeltontwikkeling, milieu en klimaat, sociale basisvoorzieningen, mensenrechten, democratisch bestuur en de aanpak van maatschappelijke knelpunten.",
        "Un compromiso multisectorial: desarrollo agrícola y ganadero, medio ambiente y clima, servicios sociales básicos, derechos humanos, gobernanza democrática y lucha contra los problemas sociales.")}</li>
      <li>{L(lang,"Une priorité aux jeunes et aux femmes : inclusion, justice sociale, égalité des genres et participation citoyenne guident les projets, plaidoyers et actions communautaires.",
        "A priority on youth and women: inclusion, social justice, gender equality and citizen participation guide GARDD-MALI’s projects, advocacy and community actions.",
        "Prioriteit voor jongeren en vrouwen: inclusie, sociale rechtvaardigheid, gendergelijkheid en burgerparticipatie vormen de leidraad voor de projecten, belangenbehartiging en gemeenschapsacties van GARDD-MALI.",
        "Prioridad a la juventud y las mujeres: la inclusión, la justicia social, la igualdad de género y la participación ciudadana guían los proyectos, la incidencia y las acciones comunitarias de GARDD-MALI.")}</li>
      <li>{L(lang,"Des partenariats à trois niveaux : collaboration avec des partenaires techniques, financiers et institutionnels locaux, nationaux et internationaux.",
        "Partnerships at three levels: collaboration with local, national and international technical, financial and institutional partners.",
        "Samenwerking op drie niveaus: partnerschappen met lokale, nationale en internationale technische, financiële en institutionele partners.",
        "Alianzas en tres niveles: colaboración con socios técnicos, financieros e institucionales locales, nacionales e internacionales.")}</li>
    </ul>
  </div>
</div></section>
<section class="section section-alt"><div class="wrap split">
  <blockquote class="quote"><p class="kicker">{L(lang,"Notre vision","Our vision","Onze visie","Nuestra visión")}</p><p>{L(lang,"« Promouvoir le bien-être social et durable des communautés, en leur permettant de satisfaire leurs besoins fondamentaux et d’être pleinement autonomes dans leur développement. »",
    "“To promote the social and lasting well-being of communities, enabling them to meet their basic needs and be fully self-reliant in their development.”",
    "“Het bevorderen van het sociale en duurzame welzijn van gemeenschappen, zodat zij in hun basisbehoeften kunnen voorzien en volledig zelfredzaam worden in hun ontwikkeling.”",
    "«Promover el bienestar social y duradero de las comunidades, permitiéndoles cubrir sus necesidades básicas y ser plenamente autónomas en su desarrollo.»")}</p></blockquote>
  <div class="prose"><p class="kicker">{L(lang,"Notre raison d’être","Our purpose","Ons doel","Nuestra razón de ser")}</p><h2>{L(lang,"Notre mission","Our mission","Onze missie","Nuestra misión")}</h2>
    <p>{L(lang,"Provoquer un changement significatif et durable au sein des populations défavorisées, à travers des actions concrètes et soutenables, afin d’améliorer durablement leurs conditions de vie.",
      "To bring about meaningful and lasting change among disadvantaged populations, through concrete and sustainable actions, in order to durably improve their living conditions.",
      "Een betekenisvolle en blijvende verandering tot stand brengen voor kwetsbare bevolkingsgroepen, via concrete en duurzame acties, om hun levensomstandigheden duurzaam te verbeteren.",
      "Impulsar un cambio significativo y duradero entre las poblaciones desfavorecidas, mediante acciones concretas y sostenibles, para mejorar de forma duradera sus condiciones de vida.")}</p>
    <p class="kicker" style="margin-top:1.4rem">{L(lang,"Portée par","Driven by","Gedragen door","Guiada por")}</p>
    <div class="mini-grid two">{drivers}</div>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Ce que nous visons","What we aim for","Waar we naar streven","Lo que buscamos")}</p><h2>{L(lang,"Nos objectifs","Our objectives","Onze doelstellingen","Nuestros objetivos")}</h2></div>
  <div class="obj-grid">{objectives}</div>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Notre méthode","Our approach","Onze aanpak","Nuestro enfoque")}</p><h2>{L(lang,"Une approche communautaire et participative","A community-based, participatory approach","Een gemeenschapsgerichte, participatieve aanpak","Un enfoque comunitario y participativo")}</h2>
  <p>{L(lang,"GARDD-MALI place les communautés au cœur de ses interventions en renforçant leurs capacités, pour qu’elles deviennent pleinement actrices de leur propre développement — à travers des projets multisectoriels, des plaidoyers et des actions communautaires.",
    "GARDD-MALI places communities at the heart of its interventions by building their capacities, so they become full actors in their own development — through multisectoral projects, advocacy and community actions.",
    "GARDD-MALI plaatst gemeenschappen centraal bij haar interventies door hun capaciteiten te versterken, zodat zij volwaardige actoren van hun eigen ontwikkeling worden — via multisectorale projecten, belangenbehartiging en gemeenschapsacties.",
    "GARDD-MALI sitúa a las comunidades en el centro de sus intervenciones fortaleciendo sus capacidades, para que se conviertan en protagonistas plenas de su propio desarrollo mediante proyectos multisectoriales, incidencia y acciones comunitarias.")}</p>
  <p>{L(lang,"Collaboration avec des partenaires techniques, financiers et institutionnels — aux niveaux local, national et international — pour amplifier l’impact et assurer la durabilité des actions.",
    "Collaboration with technical, financial and institutional partners — at local, national and international levels — to amplify impact and ensure the sustainability of our actions.",
    "Samenwerking met technische, financiële en institutionele partners — op lokaal, nationaal en internationaal niveau — om de impact te vergroten en de duurzaamheid van onze acties te waarborgen.",
    "Colaboración con socios técnicos, financieros e institucionales —a nivel local, nacional e internacional— para ampliar el impacto y garantizar la sostenibilidad de nuestras acciones.")}</p></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Ce qui nous guide","What guides us","Wat ons leidt","Lo que nos guía")}</p><h2>{L(lang,"Nos valeurs","Our values","Onze waarden","Nuestros valores")}</h2></div>
  <div class="mini-grid values">{values}</div>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"L’équipe","The team","Het team","El equipo")}</p><h2>{L(lang,"Gouvernance et équipe","Team","Team","Equipo")}</h2></div>
  <div class="team">
    <article class="person"><div class="avatar" aria-hidden="true">SK</div><h3>Salif KONE</h3><p class="role">{L(lang,"Président","President","Voorzitter","Presidente")}</p></article>
    <article class="person placeholder"><div class="avatar" aria-hidden="true">+</div><h3>{L(lang,"Autres membres de l’équipe","Additional team members","Overige teamleden","Otros miembros del equipo")}</h3><p class="role">{L(lang,"Emplacement réservé","Placeholder","Gereserveerde plek","Espacio reservado")}</p></article>
  </div>
</div></section>
{cta_band(lang)}'''
    return (L(lang, "À propos · GARDD-MALI", "About · GARDD-MALI", "Over ons · GARDD-MALI", "Nosotros · GARDD-MALI"),
            L(lang, "À propos de GARDD-MALI : vision, mission, objectifs, approche communautaire et participative, valeurs et équipe du Groupe Action Recherche pour le Développement Durable au Mali.",
              "About GARDD-MALI: vision, mission, objectives, community-based participatory approach, values and team of the Action Research Group for Sustainable Development in Mali.",
              "Over GARDD-MALI: visie, missie, doelstellingen, participatieve aanpak, waarden, juridische status en team van Groupe Action Recherche pour le Développement Durable au Mali.",
              "Sobre GARDD-MALI: visión, misión, objetivos, enfoque comunitario y participativo, valores, estatus legal y equipo de Groupe Action Recherche pour le Développement Durable au Mali."), body)
def programmes(lang):
    items = []
    for i, (ic, anchor, fr, en, bfr, ben) in enumerate(AREAS, 1):
        items.append(f'''<article class="prog" id="{anchor}"><div class="icon">{icon(ic)}</div><div><p class="kicker">{L(lang,"Domaine","Area")} 0{i}</p><h2>{L(lang, fr, en)}</h2>{bullets(lang, bfr, ben)}</div></article>''')
    body = page_hero("Programmes", L(lang, "Nos domaines d’intervention", "Our areas of intervention"),
        L(lang, "Agir sur le terrain, durablement : six domaines complémentaires au service des communautés.",
          "Acting on the ground, sustainably: six complementary areas serving communities.")) + f'''
<section class="section"><div class="wrap">{"".join(items)}</div></section>
{cta_band(lang)}'''
    return ("Programmes · GARDD-MALI",
            L(lang, "Les six domaines d’intervention de GARDD-MALI : agriculture et élevage, environnement et climat, services sociaux de base, droits humains, fléaux sociaux et gouvernance démocratique.",
              "GARDD-MALI’s six areas of intervention: agriculture and livestock, environment and climate, basic social services, human rights, social challenges and democratic governance."), body)

def results(lang):
    embassy_cap = L(lang, "Reçu à l’Ambassade des Pays-Bas au Mali, 29 juillet 2026",
                    "Received at the Embassy of the Netherlands in Mali, July 29, 2026",
                    "Ontvangen op de Nederlandse ambassade in Mali, 29 juli 2026",
                    "Recibido en la Embajada de los Países Bajos en Malí, 29 de julio de 2026")
    au_cap = L(lang, "GARDD-MALI à l’Union africaine", "GARDD-MALI at the African Union", "GARDD-MALI bij de Afrikaanse Unie", "GARDD-MALI en la Unión Africana")
    cdc_cap = L(lang, "GARDD-MALI à Africa CDC", "GARDD-MALI at Africa CDC", "GARDD-MALI bij Africa CDC", "GARDD-MALI en Africa CDC")
    map_id = L(lang, "carte", "map", "map", "map")
    body = page_hero(L(lang, "Résultats &amp; Impact", "Results &amp; Impact", "Resultaten &amp; Impact", "Resultados e Impacto"),
        L(lang, "Résultats de terrain et impact", "Field results and impact", "Veldresultaten en impact", "Resultados sobre el terreno e impacto"),
        L(lang, "Chiffres vérifiés, site de reboisement, formations communautaires, carte des interventions et engagement international de GARDD-MALI.",
          "Verified figures, reforestation site, community training, intervention map and international engagement of GARDD-MALI.",
          "Geverifieerde cijfers, herbebossingslocatie, gemeenschapsopleidingen, kaart van werkgebieden en internationale betrokkenheid van GARDD-MALI.",
          "Cifras verificadas, sitio de reforestación, formación comunitaria, mapa de intervenciones y compromiso internacional de GARDD-MALI.")) + f'''
<section class="section" id="impact"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Tableau d’impact","Impact dashboard","Impactoverzicht","Panel de impacto")}</p><h2>{L(lang,"Chiffres clés vérifiés","Verified key figures","Geverifieerde kerncijfers","Cifras clave verificadas")}</h2><p>{L(lang,"Des résultats concrets portés avec les communautés locales et nos partenaires au Mali.","Concrete results achieved alongside local communities and partners across Mali.","Concrete resultaten gerealiseerd samen met lokale gemeenschappen en partners door heel Mali.","Resultados concretos logrados junto a las comunidades locales y nuestros socios en todo Malí.")}</p></div>
  {impact_kpi_cards(lang, compact=False)}

  <div class="section-subhead"><p class="kicker">{L(lang,"Site documenté","Documented site","Gedocumenteerde locatie","Sitio documentado")}</p><h3>{L(lang,"Gomitradougou (cercle de Diéma) — Restauration, eau et formation","Gomitradougou (Diéma circle) — Restoration, water and training","Gomitradougou (cercle Diéma) — Herstel, water en opleiding","Gomitradougou (círculo de Diéma) — Restauración, agua y formación")}</h3></div>

  <article class="impact-group impact-group-physical" aria-labelledby="grp-physical">
    <header class="impact-group-head">
      <span class="impact-group-letter" aria-hidden="true">A</span>
      <div>
        <p class="project-kicker">{L(lang,"Cercle de Diéma · Gomitradougou","Diéma circle · Gomitradougou","Cercle Diéma · Gomitradougou","Círculo de Diéma · Gomitradougou")}</p>
        <h4 id="grp-physical">{L(lang,"Réalisations physiques","Physical achievements","Fysieke resultaten","Logros físicos")}</h4>
      </div>
    </header>
    <div class="impact-group-body impact-group-body-physical">
      <div class="phys-col">
        <div class="phys-stats">
          <div class="phys-stat phys-stat-land">
            <p class="phys-tag">{L(lang,"Restauration des terres et reboisement","Land restoration &amp; reforestation","Landherstel &amp; herbebossing","Restauración de tierras y reforestación")}</p>
            <p class="phys-num">20 ha</p>
            <p class="phys-text">{L(lang,"<strong>20 hectares aménagés</strong> : 19 ha de reboisement et 1 ha de maraîchage communautaire.","<strong>20 hectares developed</strong> in total: 19 ha of reforestation and 1 ha of community market gardening.","<strong>20 hectare ingericht</strong> in totaal: 19 ha herbebossing en 1 ha gemeenschappelijke groenteteelt.","<strong>20 hectáreas acondicionadas</strong> en total: 19 ha de reforestación y 1 ha de huerta comunitaria.")}</p>
            <div class="split-bar" role="img" aria-label="{L(lang,"19 ha de reboisement et 1 ha de maraîchage communautaire","19 ha reforestation and 1 ha community market gardening","19 ha herbebossing en 1 ha gemeenschappelijke groenteteelt","19 ha de reforestación y 1 ha de huerta comunitaria")}">
              <span class="split-seg split-forest" style="width:95%"></span><span class="split-seg split-garden" style="width:5%"></span>
            </div>
            <ul class="split-legend">
              <li><span class="leg-dot split-forest" aria-hidden="true"></span>{L(lang,"19 ha de reboisement","19 ha reforestation","19 ha herbebossing","19 ha de reforestación")}</li>
              <li><span class="leg-dot split-garden" aria-hidden="true"></span>{L(lang,"1 ha de maraîchage communautaire","1 ha community market gardening","1 ha gemeenschappelijke groenteteelt","1 ha de huerta comunitaria")}</li>
            </ul>
          </div>
          <div class="phys-pair">
            <div class="phys-stat">
              <p class="phys-num">{L(lang,"7 000","7,000","7.000","7.000")}</p>
              <p class="phys-text">{L(lang,"<strong>arbres plantés</strong> (11 espèces locales) adaptées au climat sahélien.","<strong>trees planted</strong> (11 local species) adapted to the Sahelian climate.","<strong>bomen geplant</strong> (11 inheemse soorten) aangepast aan het Sahelklimaat.","<strong>árboles plantados</strong> (11 especies locales) adaptadas al clima saheliano.")}</p>
            </div>
            <div class="phys-stat phys-stat-water">
              <p class="phys-tag">{L(lang,"Accès à l’eau","Access to water","Toegang tot water","Acceso al agua")}</p>
              <p class="phys-num">2</p>
              <p class="phys-text">{L(lang,"<strong>forages réalisés et équipés de bornes-fontaines</strong>.","<strong>boreholes built and equipped with water standpipes</strong>.","<strong>waterputten aangelegd en uitgerust met tappunten</strong>.","<strong>pozos construidos y equipados con fuentes de agua</strong>.")}</p>
            </div>
          </div>
          <p class="phys-note">{L(lang,"Première pépinière communautaire : 2 000 plants forestiers et fruitiers produits.","First community nursery: 2,000 forest and fruit seedlings produced.","Eerste gemeenschapskwekerij: 2.000 bos- en fruitboomzaailingen gekweekt.","Primer vivero comunitario: 2.000 plántulas forestales y frutales producidas.")}</p>
        </div>
      </div>
      <div class="chart-card chart-card-nested">
        <div class="chart-head">
          <h3>{L(lang,"Arbres plantés par espèce à Diéma (Gomitradougou)","Trees planted by species in Diéma (Gomitradougou)","Geplante bomen per soort in Diéma (Gomitradougou)","Árboles plantados por especie en Diéma (Gomitradougou)")}</h3>
          <p class="chart-sub">{L(lang,"7 000 arbres plantés, répartis sur 11 espèces locales","7,000 trees planted across 11 local species","7.000 bomen geplant, verdeeld over 11 inheemse soorten","7.000 árboles plantados en 11 especies locales")}</p>
        </div>
        {species_bar_svg(lang)}
      </div>
    </div>
  </article>

  <article class="impact-group impact-group-training" aria-labelledby="grp-training">
    <header class="impact-group-head">
      <span class="impact-group-letter" aria-hidden="true">B</span>
      <div>
        <p class="project-kicker">{L(lang,"Bénéficiaires des formations","Training beneficiaries","Deelnemers aan opleidingen","Participantes en la formación")}</p>
        <h4 id="grp-training">{L(lang,"Formations et autonomisation des femmes","Training &amp; women’s empowerment","Opleidingen &amp; versterking van vrouwen","Formación y empoderamiento de las mujeres")}</h4>
      </div>
    </header>
    <div class="impact-group-body impact-group-body-training">
      <div class="train-col">
        <p class="train-total"><span class="phys-num">59</span> <span>{L(lang,"<strong>personnes formées</strong> : 41 femmes, 16 hommes et 2 représentants institutionnels.","<strong>people trained</strong> in total: 41 women, 16 men and 2 institutional representatives.","<strong>mensen opgeleid</strong> in totaal: 41 vrouwen, 16 mannen en 2 institutionele vertegenwoordigers.","<strong>personas formadas</strong> en total: 41 mujeres, 16 hombres y 2 representantes institucionales.")}</span></p>
        <p class="train-date">{L(lang,"Formation communautaire, 26–30 mars 2026, Gomitradougou.","Community training, 26–30 March 2026, Gomitradougou.","Gemeenschapsopleiding, 26–30 maart 2026, Gomitradougou.","Formación comunitaria, 26–30 de marzo de 2026, Gomitradougou.")}</p>
        <div class="benef-tiles">
          <div class="benef-tile benef-women"><p class="benef-num">41</p><p class="benef-label">{L(lang,"Femmes","Women","Vrouwen","Mujeres")}</p><p class="benef-pct">{L(lang,"69,5 %","69.5%","69,5%","69,5 %")}</p></div>
          <div class="benef-tile benef-men"><p class="benef-num">16</p><p class="benef-label">{L(lang,"Hommes","Men","Mannen","Hombres")}</p><p class="benef-pct">{L(lang,"27,1 %","27.1%","27,1%","27,1 %")}</p></div>
          <div class="benef-tile benef-inst"><p class="benef-num">2</p><p class="benef-label">{L(lang,"Représentants institutionnels","Institutional representatives","Institutionele vertegenwoordigers","Representantes institucionales")}</p><p class="benef-pct">{L(lang,"3,4 %","3.4%","3,4%","3,4 %")}</p></div>
        </div>
        <div class="split-bar split-bar-benef" role="img" aria-label="{L(lang,"41 femmes (69,5 %), 16 hommes (27,1 %) et 2 représentants institutionnels (3,4 %)","41 women (69.5%), 16 men (27.1%) and 2 institutional representatives (3.4%)","41 vrouwen (69,5%), 16 mannen (27,1%) en 2 institutionele vertegenwoordigers (3,4%)","41 mujeres (69,5 %), 16 hombres (27,1 %) y 2 representantes institucionales (3,4 %)")}">
          <span class="split-seg benef-women" style="width:69.49%"></span><span class="split-seg benef-men" style="width:27.12%"></span><span class="split-seg benef-inst" style="width:3.39%"></span>
        </div>
        <p class="women-highlight">{L(lang,"<strong>41 femmes (69,5 %)</strong> parmi les personnes formées : les femmes sont au cœur de l’autonomisation communautaire.","<strong>41 women (69.5%)</strong> of the people trained: women are at the heart of community empowerment.","<strong>41 vrouwen (69,5%)</strong> van de opgeleide deelnemers: vrouwen staan centraal in de versterking van de gemeenschap.","<strong>41 mujeres (69,5 %)</strong> de las personas formadas: las mujeres están en el centro del empoderamiento comunitario.")}</p>
        <div class="fund-stat">
          <p class="phys-num">33</p>
          <p class="phys-text">{L(lang,"<strong>personnes formées à la gestion des caisses communautaires</strong>.","<strong>people trained in community fund management</strong>.","<strong>mensen opgeleid in het beheer van gemeenschapskassen</strong>.","<strong>personas formadas en la gestión de fondos comunitarios</strong>.")}</p>
        </div>
      </div>
      <div class="chart-card chart-card-donut chart-card-nested">
        <div class="chart-head">
          <h3>{L(lang,"Participants à la formation de mars 2026","March 2026 training participants","Deelnemers aan de opleiding van maart 2026","Participantes en la formación de marzo de 2026")}</h3>
          <p class="chart-sub">{L(lang,"Gomitradougou (26–30 mars 2026) · 59 personnes formées","Gomitradougou (26–30 March 2026) · 59 people trained","Gomitradougou (26–30 maart 2026) · 59 mensen opgeleid","Gomitradougou (26–30 de marzo de 2026) · 59 personas formadas")}</p>
        </div>
        {training_donut_svg(lang)}
      </div>
    </div>
  </article>
</div></section>

<section class="section" id="{map_id}"><div class="wrap">
  <div class="section-head">
    <div class="section-head-row">
      <p class="kicker">{L(lang,"Zones d’intervention","Areas of intervention","Werkgebieden","Zonas de intervención")}</p>
      <span class="coverage-pill">{L(lang,"11 régions + District de Bamako","11 regions + Bamako District","11 regio’s + District Bamako","11 regiones + Distrito de Bamako")}</span>
    </div>
    <h2>{L(lang,"Zones d’intervention au Mali","Areas of intervention in Mali","Werkgebieden in Mali","Zonas de intervención en Malí")}</h2>
    <p>{L(lang,"GARDD-MALI est présent dans 11 régions et le District de Bamako (découpage administratif de 2023). Les chiffres de projet détaillés sur cette page proviennent du site actuellement documenté de Gomitradougou (cercle de Diéma).","GARDD-MALI operates across 11 regions and the Bamako District (2023 administrative division). The detailed project figures shown on this page come from the currently documented Gomitradougou site (Diéma cercle).","GARDD-MALI is actief in 11 regio’s en het District Bamako (bestuurlijke indeling van 2023). De gedetailleerde projectcijfers op deze pagina zijn afkomstig van de gedocumenteerde locatie Gomitradougou (cercle Diéma).","GARDD-MALI trabaja en 11 regiones y el Distrito de Bamako (división administrativa de 2023). Las cifras detalladas de proyecto de esta página corresponden al sitio actualmente documentado de Gomitradougou (círculo de Diéma).")}</p>
  </div>
  {mali_map_svg(lang)}
</div></section>

<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Sur le terrain","In the field","In het veld","Sobre el terreno")}</p><h2>{L(lang,"Activités de terrain et actions communautaires","Field activities and community action","Veldactiviteiten en gemeenschapsacties","Actividades sobre el terreno y acción comunitaria")}</h2><p>{L(lang,"Jardins maraîchers, agroécologie, préparation de plants, plantation d’arbres et travaux communautaires au Mali.","Market gardens, agroecology, seedling preparation, tree planting and community field work in Mali.","Moestuinen, agro-ecologie, zaailingen voorbereiden, bomen planten en gemeenschappelijk veldwerk in Mali.","Huertos comunitarios, agroecología, preparación de plántulas, plantación de árboles y trabajo comunitario en Malí.")}</p></div>
  {field_grid(lang, [f[0] for f in FIELD])}
  <p class="gallery-note">{L(lang,"D’autres photos et récits de projets seront ajoutés au fur et à mesure de leur validation par GARDD-MALI.",
    "More photos and project stories will be added as GARDD-MALI approves them.",
    "Meer foto’s en projectverhalen worden toegevoegd zodra GARDD-MALI deze heeft goedgekeurd.",
    "Se añadirán más fotografías e historias de proyectos a medida que GARDD-MALI las apruebe.")}</p>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Engagement international","International engagement","Internationale betrokkenheid","Compromiso internacional")}</p><h2>{L(lang,"Rencontres et représentations","Meetings and representation","Ontmoetingen en vertegenwoordiging","Encuentros y representación")}</h2><p>{L(lang,"GARDD-MALI porte la voix des communautés auprès de ses partenaires au Mali et à l’international.","GARDD-MALI brings the voice of communities to its partners in Mali and internationally.","GARDD-MALI brengt de stem van gemeenschappen over bij partners in Mali en daarbuiten.","GARDD-MALI lleva la voz de las comunidades ante sus socios en Malí y a nivel internacional.")}</p></div>
  <div class="engage-grid">
    {photo_figure(lang, "assets/img/ambassade-pays-bas-2026.jpg", 1200, 900, embassy_cap, embassy_cap)}
    {photo_figure(lang, "assets/img/union-africaine.jpg", 1200, 1600, au_cap, au_cap, True)}
    {photo_figure(lang, "assets/img/africa-cdc.jpg", 1200, 1600, cdc_cap, cdc_cap, True)}
  </div>
  <div class="actions"><a class="btn btn-ghost" href="{href("events", lang, lang)}">{L(lang,"Voir les événements et visites","See events and visits","Bekijk evenementen en bezoeken (EN)","Ver eventos y visitas (EN)")}</a></div>
</div></section>
{cta_band(lang)}'''
    return (L(lang, "Résultats & Impact · GARDD-MALI", "Results & Impact · GARDD-MALI", "Resultaten & Impact · GARDD-MALI", "Resultados e Impacto · GARDD-MALI"),
            L(lang, "Impact vérifié et résultats de terrain de GARDD-MALI : présence dans 11 régions et le District de Bamako, 20 ha aménagés à Gomitradougou (19 ha de reboisement, 1 ha de maraîchage), 7 000 arbres plantés, 2 forages équipés de bornes-fontaines et 59 personnes formées.",
              "Verified impact and field results of GARDD-MALI: active across 11 regions and Bamako District, 20 ha developed in Gomitradougou (19 ha reforestation, 1 ha market gardening), 7,000 trees planted, 2 boreholes with water standpipes and 59 people trained.",
              "Geverifieerde impact en veldresultaten van GARDD-MALI: actief in 11 regio’s en District Bamako, 20 ha ingericht in Gomitradougou (19 ha herbebossing, 1 ha groenteteelt), 7.000 bomen geplant, 2 waterputten met tappunten en 59 mensen opgeleid.",
              "Impacto verificado y resultados sobre el terreno de GARDD-MALI: presencia en 11 regiones y el Distrito de Bamako, 20 ha acondicionadas en Gomitradougou (19 ha de reforestación, 1 ha de huerta comunitaria), 7.000 árboles plantados, 2 pozos con fuentes de agua y 59 personas formadas."), body)
PUB_CATS = [
 ("research", "Articles scientifiques &amp; recherche", "Scientific articles &amp; research papers"),
 ("analysis", "Analyses &amp; tribunes", "Analyses &amp; opinion"),
 ("blog", "Blog de terrain", "Field blog"),
 ("reports", "Rapports", "Reports"),
]

def publications(lang):
    soon = L(lang, "Bientôt disponible", "Coming soon")
    items = [
      ("research", L(lang, "Article scientifique", "Scientific article"),
       L(lang, "Emplacement réservé à un article scientifique ou un travail de recherche de l’équipe de GARDD-MALI ou de chercheurs partenaires.",
         "Placeholder for a scientific article or research paper by the GARDD-MALI team or partner researchers.")),
      ("blog", L(lang, "Article du blog de terrain", "Field blog post"),
       L(lang, "Emplacement réservé à un article de blog : expériences de terrain, leçons apprises, actualités des projets et recommandations pratiques.",
         "Placeholder for a blog post: field experiences, lessons learned, project updates and practical recommendations.")),
      ("reports", L(lang, "Rapport public", "Public report"),
       L(lang, "Emplacement réservé aux rapports publics que GARDD-MALI préparera et approuvera pour publication.",
         "Placeholder for the public reports GARDD-MALI prepares and approves for publication.")),
    ]
    cat_label = {k: L(lang, fr, en) for k, fr, en in PUB_CATS}
    published = f'''<article class="pub-card pub-published pub-with-photo" data-cat="analysis" id="youth-cphia">
      <figure class="pub-photo"><img src="{asset("assets/img/cphia-2026-salif.jpg", lang)}" width="1000" height="1333" loading="lazy" decoding="async" alt="{L(lang, "Salif Kone devant la bannière officielle de l’International CPHIA 2026 et de l’Union africaine", "Salif Kone standing in front of the official International CPHIA 2026 and African Union backdrop")}"></figure>
      <div class="pub-body">
      <div class="pub-top"><span class="badge badge-analysis">{cat_label["analysis"]}</span><span class="pill pill-source">{L(lang,"Newsletter ONU Femmes, 2e édition","UN Women Newsletter, 2nd edition")}</span></div>
      <h3>{L(lang,"Du Youth CPHIA à l’action : la jeunesse africaine au cœur de la santé, du climat et de la coopération",
              "From Youth CPHIA to Action: African Youth at the Heart of Health, Climate and Cooperation")}</h3>
      <p class="pub-meta"><span>{L(lang,"Salif Kone, Président de GARDD-MALI","Salif Kone, President of GARDD-MALI")}</span></p>
      <p class="pub-meta pub-date"><time datetime="2026-12-04">{L(lang,"Publié en ligne le 4 décembre 2026 · Newsletter ONU Femmes (2e édition)","Published online 4 December 2026 · UN Women Newsletter (2nd edition)")}</time></p>
      <p class="pub-summary">{L(lang,"Dans cet article, Salif Kone revient sur son expérience au CPHIA 2026. Il souligne l’importance de transformer les connaissances, les discussions et les liens tissés en actions concrètes pour la santé, la résilience climatique et le développement durable à travers l’Afrique.",
        "In this article, Salif Kone reflects on his experience at CPHIA 2026. He highlights the importance of turning knowledge, discussions and connections into concrete action for health, climate resilience and sustainable development across Africa.")}</p>
      <div class="pub-actions"><a class="btn btn-primary" href="http://eepurl.com/rcLTtJhraR" target="_blank" rel="noopener noreferrer">{L(lang,"Lire la publication originale","Read the original publication")}</a></div>
      </div>
    </article>'''
    cards = published + "".join(f'''<article class="pub-card" data-cat="{cat}">
      <div class="pub-top"><span class="badge badge-{cat}">{cat_label[cat]}</span><span class="pill">{soon}</span></div>
      <h3>{title}</h3>
      <p class="pub-meta"><span>{L(lang,"Date : à venir","Date: to be announced")}</span><span aria-hidden="true">·</span><span>{L(lang,"Auteur(s) : à confirmer","Author(s): to be confirmed")}</span></p>
      <p class="pub-summary">{summary}</p>
      <div class="pub-actions"><span class="btn btn-ghost is-disabled" aria-disabled="true">{L(lang,"Lire","Read")}</span><span class="btn btn-ghost is-disabled" aria-disabled="true">{L(lang,"Télécharger PDF","Download PDF")}</span></div>
    </article>''' for cat, title, summary in items)
    tabs = f'<button type="button" class="filter-tab is-active" data-filter="all" aria-pressed="true">{L(lang,"Tout","All")}</button>' + "".join(
        f'<button type="button" class="filter-tab" data-filter="{k}" aria-pressed="false">{L(lang, fr, en)}</button>' for k, fr, en in PUB_CATS)
    cat_intro = {
      "research": L(lang, "Articles et travaux de recherche de l’équipe et de chercheurs partenaires.", "Articles and research by the team and partner researchers."),
      "analysis": L(lang, "Réflexions sur le développement durable, le climat, l’agroécologie, la biodiversité et l’agriculture.", "Reflections on sustainable development, climate, agroecology, biodiversity and agriculture."),
      "blog": L(lang, "Expériences de terrain, leçons apprises, actualités des projets et recommandations pratiques.", "Field experiences, lessons learned, project updates and practical recommendations."),
      "reports": L(lang, "Rapports publics, publiés après validation par GARDD-MALI.", "Public reports, published after approval by GARDD-MALI."),
    }
    article_ld = {
      "@context": "https://schema.org",
      "@type": "Article",
      "headline": L(lang, "Du Youth CPHIA à l’action : la jeunesse africaine au cœur de la santé, du climat et de la coopération",
                    "From Youth CPHIA to Action: African Youth at the Heart of Health, Climate and Cooperation"),
      "author": {"@type": "Person", "name": "Salif Kone", "jobTitle": L(lang, "Président de GARDD-MALI", "President of GARDD-MALI")},
      "publisher": {"@type": "Organization", "name": "ONU Femmes" if lang == "fr" else "UN Women"},
      "datePublished": "2026-12-04",
      "image": BASE + "assets/img/cphia-2026-salif.jpg",
      "url": "http://eepurl.com/rcLTtJhraR",
      "inLanguage": lang,
      "isPartOf": {"@type": "PublicationIssue", "name": L(lang, "Newsletter ONU Femmes, 2e édition", "UN Women Newsletter, 2nd edition")},
    }
    article_ld_html = '<script type="application/ld+json">\n' + json.dumps(article_ld, ensure_ascii=False, indent=2) + '\n</script>\n'
    cat_list = "".join(f'<li><strong>{L(lang, fr, en)}</strong><span>{cat_intro[k]}</span></li>' for k, fr, en in PUB_CATS)
    body = page_hero("Publications",
        L(lang, "Publications scientifiques, Rapports &amp; Blog", "Scientific Publications, Reports &amp; Blog"),
        L(lang, "Articles scientifiques, analyses, blog de terrain et rapports publics de GARDD-MALI. Découvrez la première analyse publiée et les rubriques à venir.",
          "Scientific articles, analyses, field blog and public reports from GARDD-MALI. Read the first published analysis and explore the upcoming categories.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Rubriques","Categories")}</p><h2>{L(lang,"Quatre rubriques pour suivre nos travaux","Four categories to follow our work")}</h2></div>
  <ul class="cat-overview">{cat_list}</ul>
</div></section>
<section class="section section-alt"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Bibliothèque","Library")}</p><h2>{L(lang,"Nos publications","Our publications")}</h2><p>{L(lang,"Les emplacements réservés sont clairement identifiés. Aucun contenu n’est publié avant validation par GARDD-MALI.",
    "Placeholders are clearly labeled. No content is published before approval by GARDD-MALI.")}</p></div>
  <div class="filter-tabs" role="group" aria-label="{L(lang,"Filtrer par rubrique","Filter by category")}">{tabs}</div>
  <p class="filter-count" aria-live="polite" data-one="{L(lang,"publication affichée","publication shown")}" data-many="{L(lang,"publications affichées","publications shown")}"></p>
  <div class="pub-cards" id="pub-cards">{cards}</div>
</div></section>
{cta_band(lang)}
{article_ld_html}<script>
(function(){{
  var tabs=[].slice.call(document.querySelectorAll('.filter-tab'));
  var cards=[].slice.call(document.querySelectorAll('.pub-card'));
  var count=document.querySelector('.filter-count');
  if(!tabs.length) return;
  function apply(f){{
    var n=0;
    cards.forEach(function(c){{ var show=(f==='all'||c.getAttribute('data-cat')===f); c.hidden=!show; if(show) n++; }});
    tabs.forEach(function(t){{ var on=t.getAttribute('data-filter')===f; t.classList.toggle('is-active',on); t.setAttribute('aria-pressed',on?'true':'false'); }});
    if(count) count.textContent=n+' '+(n>1?count.getAttribute('data-many'):count.getAttribute('data-one'));
  }}
  tabs.forEach(function(t){{ t.addEventListener('click', function(){{ apply(t.getAttribute('data-filter')); }}); }});
  apply('all');
}})();
</script>'''
    return (L(lang, "Publications scientifiques, Rapports &amp; Blog · GARDD-MALI", "Scientific Publications, Reports &amp; Blog · GARDD-MALI"),
            L(lang, "Publications scientifiques, rapports et blog de terrain de GARDD-MALI : articles scientifiques et recherche, analyses et tribunes, blog de terrain, rapports.",
              "GARDD-MALI scientific publications, reports and field blog: scientific articles and research, analyses and opinion, field blog, reports."), body)

def events(lang):
    t = T[lang]
    embassy_alt = L(lang, "Délégation de GARDD-MALI reçue à l’Ambassade des Pays-Bas au Mali",
                    "GARDD-MALI delegation received at the Embassy of the Netherlands in Mali")
    review = L(lang, "Les événements sont publiés après validation par GARDD-MALI.",
               "Events are published after review by GARDD-MALI.")
    subj = L(lang, "Proposition%20d%E2%80%99%C3%A9v%C3%A9nement%20%E2%80%93%20GARDD-MALI",
             "Event%20proposal%20%E2%80%93%20GARDD-MALI")
    body = page_hero(L(lang, "Agenda", "Agenda"), L(lang, "Événements &amp; Visites", "Events &amp; Visits"),
        L(lang, "Les visites, rencontres et événements de GARDD-MALI, au Mali et à l’international.",
          "GARDD-MALI’s visits, meetings and events, in Mali and internationally.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Événements","Events")}</p><h2>{L(lang,"Visites et rencontres","Visits and meetings")}</h2></div>
  <div class="event-grid">
    <article class="event-card">
      <div class="event-media"><img src="{asset("assets/img/ambassade-pays-bas-2026.jpg", lang)}" width="1200" height="900" alt="{embassy_alt}" loading="lazy" decoding="async"></div>
      <div class="event-body">
        <span class="badge badge-visit">{L(lang,"Visite","Visit")}</span>
        <h3>{L(lang,"Réception à l’Ambassade des Pays-Bas au Mali","Reception at the Embassy of the Netherlands in Mali")}</h3>
        <ul class="event-meta">
          <li><span class="lbl">{L(lang,"Date","Date")}</span><time datetime="2026-07-29">{L(lang,"29 juillet 2026","July 29, 2026")}</time></li>
          <li><span class="lbl">{L(lang,"Lieu","Venue")}</span><span>{L(lang,"Ambassade des Pays-Bas au Mali","Embassy of the Netherlands in Mali")}</span></li>
        </ul>
        <p>{L(lang,"Le 29 juillet 2026, GARDD-MALI a eu l’honneur d’être reçu à l’Ambassade des Pays-Bas au Mali.",
              "On July 29, 2026, GARDD-MALI had the honour of being received at the Embassy of the Netherlands in Mali.")}</p>
      </div>
    </article>
    <article class="event-card event-soon">
      <div class="event-media event-media-ph" aria-hidden="true">{icon("people")}</div>
      <div class="event-body">
        <span class="pill">{L(lang,"À venir","Coming soon")}</span>
        <h3>{L(lang,"Prochains événements et visites","Upcoming events and visits")}</h3>
        <ul class="event-meta">
          <li><span class="lbl">{L(lang,"Date","Date")}</span><span>{L(lang,"À annoncer","To be announced")}</span></li>
          <li><span class="lbl">{L(lang,"Lieu","Venue")}</span><span>{L(lang,"À annoncer","To be announced")}</span></li>
        </ul>
        <p>{L(lang,"Les prochains événements et visites de GARDD-MALI seront annoncés ici.",
              "GARDD-MALI’s upcoming events and visits will be announced here.")}</p>
        <!-- Optional external registration link, once an event provides one:
        <a class="btn btn-primary" href="REGISTRATION_URL" target="_blank" rel="noopener">{L(lang,"S’inscrire","Register")}</a>
        -->
      </div>
    </article>
  </div>
  <p class="review-note">{review}</p>
</div></section>
<section class="section section-alt" id="proposer"><div class="wrap propose">
  <div class="prose">
    <p class="kicker">{L(lang,"Participer","Get involved")}</p>
    <h2>{L(lang,"Proposer un événement","Propose an event")}</h2>
    <p>{L(lang,"Vous organisez un événement, une rencontre ou une visite en lien avec le développement durable au Mali ? Écrivez-nous pour le proposer à GARDD-MALI. Merci d’indiquer le titre, la description, la date et l’heure, le lieu, l’organisateur et ses coordonnées, ainsi que toute information utile.",
      "Are you organising an event, meeting or visit related to sustainable development in Mali? Write to us to propose it to GARDD-MALI. Please include the title, description, date and time, venue, organiser and contact details, and any useful information.")}</p>
    <div class="actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={subj}">{L(lang,"Proposer un événement par e-mail","Propose an event by email")}</a></div>
    <p class="email-plain">{L(lang,"Adresse e-mail :","Email address:")} <a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p>
    <p class="review-note">{review}</p>
  </div>
  <div class="form-slot">
    <!--
      GOOGLE FORM — ready spot for a GARDD-MALI form (owned by GARDD-MALI).
      Option A, link button: replace the placeholder below with
        <a class="btn btn-accent" href="https://forms.gle/XXXXXXXX" target="_blank" rel="noopener">FORM_BUTTON_LABEL</a>
      Option B, embed: replace the placeholder below with
        <iframe src="https://docs.google.com/forms/d/e/FORM_ID/viewform?embedded=true" title="FORM_TITLE" width="100%" height="900" loading="lazy">…</iframe>
      Keep the site static: no login, no back-end storage.
    -->
    <div class="form-slot-ph">
      <div class="icon">{icon("mail")}</div>
      <p class="form-slot-title">{L(lang,"Formulaire de proposition","Proposal form")}</p>
      <p>{L(lang,"Un formulaire en ligne pourra être proposé ici. En attendant, écrivez-nous par e-mail.","An online form may be offered here. In the meantime, please write to us by email.")}</p>
      <span class="pill">{L(lang,"Bientôt disponible","Coming soon")}</span>
    </div>
  </div>
</div></section>
{cta_band(lang)}'''
    return (L(lang, "Événements &amp; Visites · GARDD-MALI", "Events &amp; Visits · GARDD-MALI"),
            L(lang, "Événements et visites de GARDD-MALI, dont la réception à l’Ambassade des Pays-Bas au Mali le 29 juillet 2026, et comment proposer un événement.",
              "GARDD-MALI events and visits, including the reception at the Embassy of the Netherlands in Mali on July 29, 2026, and how to propose an event."), body)

PARTNERS_NETWORKS = [
    {
        "img": "assets/img/coacps-logo.jpg",
        "w": 480,
        "h": 480,
        "pill_fr": "Membre du réseau",
        "pill_en": "Network member",
        "pill_nl": "Netwerklid",
        "pill_es": "Miembro de la red",
        "name_fr": "COACPS",
        "name_en": "COACPS",
        "name_nl": "COACPS",
        "name_es": "COACPS",
        "alt_fr": "Logo de la Coalition des Organisations Africaines pour le Climat, la Paix et la Sécurité (COACPS)",
        "alt_en": "Logo of the Coalition of African Organisations for Climate, Peace and Security (COACPS)",
        "alt_nl": "Logo van de Coalition of African Organisations for Climate, Peace and Security (COACPS)",
        "alt_es": "Logotipo de la Coalition of African Organisations for Climate, Peace and Security (COACPS)",
        "caption_fr": "Coalition des Organisations Africaines pour le Climat, la Paix et la Sécurité (COACPS) : réseau panafricain engagé face aux défis du changement climatique, de la paix et de la sécurité en Afrique.",
        "caption_en": "Coalition of African Organisations for Climate, Peace and Security (COACPS): a pan-African network addressing climate change, peacebuilding and security challenges across Africa.",
        "caption_nl": "Coalition of African Organisations for Climate, Peace and Security (COACPS): een pan-Afrikaans netwerk dat zich inzet voor klimaatverandering, vredesopbouw en veiligheidsvraagstukken in Afrika.",
        "caption_es": "Coalition of African Organisations for Climate, Peace and Security (COACPS): una red panafricana que aborda los retos del cambio climático, la construcción de la paz y la seguridad en África.",
    },
]

def partner(lang):
    t = T[lang]
    cards = "".join(
        f'<article class="ptype"><h3>{L(lang, a, b, WHY_NL[b][0], WHY_ES[b][0])}</h3><p>{L(lang, c, d, WHY_NL[b][1], WHY_ES[b][1])}</p></article>'
        for a, b, c, d in WHY)
    net_cards = "".join(f'''<article class="network-card">
      <div class="network-logo-frame">
        <img src="{asset(p["img"], lang)}" width="{p["w"]}" height="{p["h"]}" alt="{L(lang, p["alt_fr"], p["alt_en"], p["alt_nl"], p["alt_es"])}" loading="lazy" decoding="async">
      </div>
      <div class="network-body">
        <span class="network-pill">{L(lang, p["pill_fr"], p["pill_en"], p["pill_nl"], p["pill_es"])}</span>
        <h3>{L(lang, p["name_fr"], p["name_en"], p["name_nl"], p["name_es"])}</h3>
        <p>{L(lang, p["caption_fr"], p["caption_en"], p["caption_nl"], p["caption_es"])}</p>
      </div>
    </article>''' for p in PARTNERS_NETWORKS)
    body = page_hero(L(lang, "Partenariats", "Partner", "Samenwerken", "Alianzas"), L(lang, "Pourquoi collaborer avec GARDD-MALI ?", "Why partner with GARDD-MALI?", "Waarom samenwerken met GARDD-MALI?", "¿Por qué colaborar con GARDD-MALI?"),
        L(lang, "Un partenaire fiable, ancré auprès des communautés à travers le Mali.",
          "A reliable partner, rooted with communities across Mali.",
          "Een betrouwbare partner, geworteld in gemeenschappen door heel Mali.",
          "Un socio fiable, arraigado junto a las comunidades en todo Malí.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Un partenaire fiable","A reliable partner","Een betrouwbare partner","Un socio fiable")}</p><h2>{L(lang,"Six raisons de collaborer","Six reasons to work together","Zes redenen om samen te werken","Seis razones para colaborar")}</h2></div>
  <div class="partner-types">{cards}</div>
  <div class="actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={t["subj_partner"]}">{L(lang,"Proposer un partenariat","Propose a partnership","Stel een samenwerking voor","Proponer una alianza")}</a><a class="btn btn-ghost" href="{href("support", lang, lang)}">{L(lang,"Nous soutenir","Support us","Steun ons (EN)","Apoyarnos (EN)")}</a></div>
  <p style="margin-top:1rem;color:var(--muted)">{L(lang,"Adresse e-mail :","Email address:","E-mailadres:","Correo electrónico:")} <a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p>
</div></section>
<section class="section section-alt" id="{L(lang,"reseaux","networks","networks","networks")}"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Réseaux &amp; coalitions","Networks &amp; coalitions","Netwerken &amp; coalities","Redes y coaliciones")}</p><h2>{L(lang,"Nos partenaires et réseaux","Our partners &amp; networks","Onze partners &amp; netwerken","Nuestros socios y redes")}</h2></div>
  <div class="networks-grid">{net_cards}</div>
</div></section>
{cta_band(lang)}'''
    return (L(lang, "Partenariats · GARDD-MALI", "Partner · GARDD-MALI", "Samenwerken · GARDD-MALI", "Alianzas · GARDD-MALI"),
            L(lang, "Devenir partenaire de GARDD-MALI : une présence auprès des communautés à travers le Mali, gouvernance participative, approche multisectorielle et engagement des jeunes et des femmes.",
              "Partner with GARDD-MALI: a presence alongside communities across Mali, participatory governance, a multisectoral approach and engaged youth and women.",
              "Samenwerken met GARDD-MALI: aanwezig naast gemeenschappen door heel Mali, participatief bestuur, een multisectorale aanpak en betrokken jongeren en vrouwen.",
              "Colaborar con GARDD-MALI: presencia junto a las comunidades en todo Malí, gobernanza participativa, enfoque multisectorial y jóvenes y mujeres comprometidos."), body)

def support(lang):
    t = T[lang]
    ways = [
      (L(lang, "Particuliers", "Individuals"),
       L(lang, "Soutenir, à titre personnel, les actions menées avec les communautés.",
         "Support, as an individual, the actions carried out with communities.")),
      (L(lang, "Entreprises", "Companies"),
       L(lang, "Associer votre entreprise à des initiatives de développement durable au Mali.",
         "Involve your company in sustainable development initiatives in Mali.")),
      (L(lang, "Partenaires de développement", "Development partners"),
       L(lang, "Accompagner des programmes portés avec et pour les communautés.",
         "Support programmes carried out with and for communities.")),
    ]
    way_cards = "".join(f'<article class="ptype"><h3>{a}</h3><p>{b}</p></article>' for a, b in ways)
    enables = "".join(
        f'<li><strong>{L(lang, fr, en)}</strong> — {L(lang, bfr[0], ben[0])}</li>'
        for _, _, fr, en, bfr, ben in AREAS)
    body = page_hero(L(lang, "Nous soutenir", "Support us"),
        L(lang, "Soutenir GARDD-MALI", "Support GARDD-MALI"),
        L(lang, "Votre soutien aide les communautés à être actrices de leur développement humain et environnemental durable.",
          "Your support helps communities drive their own sustainable human and environmental development.")) + f'''
<section class="section"><div class="wrap">
  <div class="section-head"><p class="kicker">{L(lang,"Contribuer","Contribute")}</p><h2>{L(lang,"Comment contribuer","Ways to contribute")}</h2><p>{L(lang,"Chacun peut contribuer, à sa mesure, au développement humain et environnemental durable des communautés.","Everyone can contribute, in their own way, to the sustainable human and environmental development of communities.")}</p></div>
  <div class="partner-types">{way_cards}</div>
</div></section>
<section class="section section-alt"><div class="wrap split support-split">
  <div class="prose"><p class="kicker">{L(lang,"Impact","Impact")}</p><h2>{L(lang,"Ce que votre soutien rend possible","What support makes possible")}</h2>
    <ul class="bullets">{enables}</ul>
  </div>
  <div class="bank-card">
    <div class="icon">{icon("bank")}</div>
    <h2>{L(lang,"Virement bancaire","Bank transfer")}</h2>
    <p class="bank-soon">{L(lang,"Coordonnées bancaires bientôt disponibles","Bank details coming soon")}</p>
    <p>{L(lang,"Aucun paiement en ligne n’est proposé pour le moment. Pour toute question, écrivez-nous.",
      "No online payment is offered at this time. For any question, please write to us.")}</p>
    <div class="actions support-actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={t["subj_support"]}">{L(lang,"Écrire à GARDD-MALI","Email GARDD-MALI")}</a>{wa_button(lang)}</div>
    <p class="wa-line">{wa_link(lang)}</p>
  </div>
</div></section>
{cta_band(lang)}'''
    return (L(lang, "Nous soutenir · GARDD-MALI", "Support Us · GARDD-MALI"),
            L(lang, "Soutenir GARDD-MALI : comment les particuliers, les entreprises et les partenaires de développement peuvent contribuer aux actions menées avec les communautés au Mali.",
              "Support GARDD-MALI: how individuals, companies and development partners can contribute to actions carried out with communities in Mali."), body)

def contact(lang):
    t = T[lang]
    body = page_hero("Contact", L(lang, "Nous contacter", "Contact us"),
        L(lang, "Une question, une proposition de partenariat ou de soutien ? Écrivez-nous ou appelez-nous.",
          "A question, or a partnership or support proposal? Write to us or call us.")) + f'''
<section class="section"><div class="wrap contact-grid">
  <div class="contact-card">
    <h2>{L(lang,"Coordonnées","Contact details")}</h2>
    <ul class="contact-list">
      <li><span class="ci">{icon("pin")}</span><span><span class="lbl">{L(lang,"Siège social","Head office")}</span><span>Sikasso, {L(lang,"Quartier Kamalé Sirakoro, Route de Koutiala","Kamalé Sirakoro District, Koutiala Road")}</span></span></li>
      <li><span class="ci">{icon("pin")}</span><span><span class="lbl">{L(lang,"Bureau de coordination","Coordination office")}</span><span>Bamako, {L(lang,"Faladiè, près de l’IJA","Faladiè, near the IJA")}</span></span></li>
      <li><span class="ci">{icon("mail")}</span><span><span class="lbl">E-mail</span><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></span></li>
      <li><span class="ci">{icon("phone")}</span><span><span class="lbl">{L(lang,"Téléphone","Phone")}</span><a href="tel:+22375830310">+223 75 83 03 10</a></span></li>
      <li><span class="ci">{icon("phone")}</span><span><span class="lbl">{L(lang,"Téléphone","Phone")}</span><a href="tel:+22396102042">+223 96 10 20 42</a></span></li>
      <li><span class="ci">{icon("whatsapp")}</span><span><span class="lbl">WhatsApp</span><a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer">{WHATSAPP_NUM}</a></span></li>
    </ul>
    <div class="actions"><a class="btn btn-primary" href="mailto:{EMAIL}?subject={t["subj_contact"]}">{L(lang,"Envoyer un e-mail","Send an email")}</a>{wa_button(lang)}</div>
  </div>
  <div class="contact-card">
    <h2>{L(lang,"Suivez-nous","Follow us")}</h2>
    <p style="color:var(--muted)">{L(lang,"Retrouvez GARDD-MALI sur les réseaux sociaux.","Find GARDD-MALI on social media.")}</p>
    {socials_html()}
  </div>
</div></section>'''
    return ("Contact · GARDD-MALI",
            L(lang, "Contacter GARDD-MALI au Mali, par e-mail, téléphone ou WhatsApp.",
              "Contact GARDD-MALI in Mali, by email, phone, or WhatsApp."), body)

def legal_notice(lang):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a>'
    studio = '<a href="https://goodpagesstudio.github.io/" target="_blank" rel="noopener">Good Pages Studio</a>'
    host = '<a href="https://pages.github.com/" target="_blank" rel="noopener">GitHub Pages</a>'
    wa = f'<a href="{WHATSAPP_URL}" target="_blank" rel="noopener noreferrer">{WHATSAPP_NUM}</a>'
    body = page_hero(L(lang, "Informations légales", "Legal information"),
        L(lang, "Mentions légales", "Legal Notice"),
        L(lang, "Informations sur l’éditeur, les coordonnées, la conception et l’hébergement de ce site.",
          "Information about the publisher, contact details, design and hosting of this website.")) + f'''
<section class="section"><div class="wrap legal-doc">
  <h2>{L(lang, "Éditeur du site", "Publisher")}</h2>
  <p>{L(lang, "Ce site est édité par <strong>GARDD-MALI</strong> (Groupe Action Recherche pour le Développement Durable au Mali), une organisation malienne à but non lucratif, apolitique et laïque.",
        "This website is published by <strong>GARDD-MALI</strong> (Groupe Action Recherche pour le Développement Durable au Mali), a Malian non-profit organisation that is non-political and secular.")}</p>

  <h2>{L(lang, "Statut juridique", "Legal status")}</h2>
  <ul class="legal-list">
    <li>{L(lang, "Association à but non lucratif régie par la loi n° 04-038 du 5 août 2004",
           "Non-profit association under Law No. 04-038 of 5 August 2004")}</li>
    <li><strong>{L(lang, "Récépissé d’enregistrement", "Registration receipt")}</strong>{L(lang, " : ", ": ")}{L(lang, "n° 2021-138/PC-Sik (Sikasso)", "No. 2021-138/PC-Sik (Sikasso)")}</li>
    <li><strong>{L(lang, "Fondée le", "Founded")}</strong>{L(lang, " : ", ": ")}{L(lang, "7 juillet 2021", "7 July 2021")}</li>
  </ul>

  <h2>{L(lang, "Bureaux", "Offices")}</h2>
  <ul class="legal-list">
    <li><strong>{L(lang, "Siège social", "Head office")}</strong>{L(lang, " : ", ": ")}Sikasso, {L(lang, "Quartier Kamalé Sirakoro, Route de Koutiala", "Kamalé Sirakoro District, Koutiala Road")}</li>
    <li><strong>{L(lang, "Bureau de coordination", "Coordination office")}</strong>{L(lang, " : ", ": ")}Bamako, {L(lang, "Faladiè, près de l’IJA", "Faladiè, near the IJA")}</li>
  </ul>

  <h2>Contact</h2>
  <ul class="legal-list">
    <li><strong>E-mail</strong>{L(lang, " : ", ": ")}{mail}</li>
    <li><strong>{L(lang, "Téléphone", "Phone")}</strong>{L(lang, " : ", ": ")}<a href="tel:+22375830310">+223 75 83 03 10</a></li>
    <li><strong>WhatsApp</strong>{L(lang, " : ", ": ")}{wa}</li>
    <li><strong>{L(lang, "Téléphone", "Phone")}</strong>{L(lang, " : ", ": ")}<a href="tel:+22396102042">+223 96 10 20 42</a></li>
  </ul>

  <h2>{L(lang, "Directeur de la publication", "Publication director")}</h2>
  <p>{L(lang, "Salif KONE, Président", "Salif KONE, President")}</p>

  <h2>{L(lang, "Conception et réalisation", "Design and build")}</h2>
  <p>{L(lang, f"Site réalisé gratuitement par {studio}.", f"Designed and built free of charge by {studio}.")}</p>

  <h2>{L(lang, "Hébergement", "Hosting")}</h2>
  <p>{L(lang, f"Ce site est hébergé par {host}, un service exploité par GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.",
        f"This website is hosted on {host}, a service operated by GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA.")}</p>

  <h2>{L(lang, "Propriété intellectuelle", "Intellectual property")}</h2>
  <p>{L(lang, "Les textes, photos et logos de ce site appartiennent à GARDD-MALI, sauf mention contraire.",
        "The texts, photos and logos on this website belong to GARDD-MALI, unless stated otherwise.")}</p>

  <p class="legal-more"><a href="{href("privacy", lang, lang)}">{L(lang, "Confidentialité et cookies →", "Privacy &amp; Cookies →")}</a></p>
</div></section>'''
    return (L(lang, "Mentions légales · GARDD-MALI", "Legal Notice · GARDD-MALI"),
            L(lang, "Mentions légales de GARDD-MALI : éditeur du site, bureaux à Sikasso et à Bamako, coordonnées, directeur de la publication, conception et hébergement.",
              "Legal notice of GARDD-MALI: website publisher, offices in Sikasso and Bamako, contact details, publication director, design and hosting."), body)

def privacy(lang):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a>'
    gh_privacy = ('<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" '
                  'target="_blank" rel="noopener">' + L(lang, "déclaration de confidentialité de GitHub", "GitHub’s Privacy Statement") + '</a>')
    body = page_hero(L(lang, "Informations légales", "Legal information"),
        L(lang, "Confidentialité et cookies", "Privacy &amp; Cookies"),
        L(lang, "Comment ce site traite les données des visiteurs, expliqué simplement.",
          "How this website handles visitor data, explained simply.")) + f'''
<section class="section"><div class="wrap legal-doc">
  <h2>{L(lang, "Un site d’information statique", "A static informational website")}</h2>
  <p>{L(lang, "Ce site est un site d’information statique. Il ne propose ni formulaire, ni compte, ni connexion, et il ne collecte ni ne conserve lui-même aucune donnée personnelle.",
        "This is a static informational website. It has no forms, accounts or logins, and it does not collect or store any personal data itself.")}</p>

  <h2>{L(lang, "Cookies et suivi", "Cookies and tracking")}</h2>
  <p>{L(lang, "Ce site n’utilise aucun cookie, aucun outil de mesure d’audience et aucun script publicitaire ou de suivi.",
        "This website uses no cookies, no analytics, and no advertising or tracking scripts.")}</p>

  <h2>{L(lang, "Liens e-mail et WhatsApp", "Email and WhatsApp links")}</h2>
  <p>{L(lang, "Les liens e-mail (<code>mailto:</code>) et WhatsApp (<code>wa.me</code>) ouvrent votre propre application de messagerie, et votre message est envoyé directement à GARDD-MALI. Rien ne transite par le site ni n’y est conservé. GARDD-MALI utilise ces messages uniquement pour vous répondre et ne les vend ni ne les partage.",
        "Email (<code>mailto:</code>) and WhatsApp (<code>wa.me</code>) links open your own messaging app, and your message is sent directly to GARDD-MALI. Nothing passes through or is stored on the website. GARDD-MALI uses these messages only to reply to you and does not sell or share them.")}</p>

  <h2>{L(lang, "Réseaux sociaux", "Social media")}</h2>
  <p>{L(lang, "Les icônes des réseaux sociaux (Facebook, LinkedIn, X, Instagram, TikTok, YouTube) sont de simples liens sortants. Une fois que vous cliquez dessus, la politique de confidentialité de chaque plateforme s’applique.",
        "The social media icons (Facebook, LinkedIn, X, Instagram, TikTok, YouTube) are plain outbound links. Once you click one, that platform’s own privacy policy applies.")}</p>

  <h2>{L(lang, "Hébergement et sécurité", "Hosting and security")}</h2>
  <p>{L(lang, f"Ce site est hébergé sur GitHub Pages via une connexion chiffrée (HTTPS). Comme tout hébergeur web, GitHub peut enregistrer des données techniques de base (comme les adresses IP) à des fins de sécurité, conformément à la {gh_privacy}.",
        f"This website is hosted on GitHub Pages over an encrypted connection (HTTPS). Like any web host, GitHub may log basic technical data (such as IP addresses) for security purposes, under {gh_privacy}.")}</p>

  <h2>{L(lang, "Vos droits", "Your rights")}</h2>
  <p>{L(lang, f"Vous pouvez demander l’accès, la correction ou la suppression de tout message ou de toute donnée que vous avez envoyé à GARDD-MALI, en écrivant à {mail}.",
        f"You can request access to, correction of, or deletion of any message or data you have sent to GARDD-MALI by emailing {mail}.")}</p>

  <h2>{L(lang, "Mises à jour de cette page", "Updates to this page")}</h2>
  <p>{L(lang, "Si des formulaires intégrés ou des widgets tiers sont ajoutés plus tard, cette page sera mise à jour.",
        "If embedded forms or third-party widgets are added later, this page will be updated.")}</p>
  <p class="legal-updated">{L(lang, "Dernière mise à jour : Décembre 2026", "Last updated: December 2026")}</p>

  <p class="legal-more"><a href="{href("legal", lang, lang)}">{L(lang, "← Mentions légales", "← Legal Notice")}</a></p>
</div></section>'''
    return (L(lang, "Confidentialité et cookies · GARDD-MALI", "Privacy &amp; Cookies · GARDD-MALI"),
            L(lang, "Confidentialité et cookies sur le site de GARDD-MALI : site statique sans cookies ni suivi, liens e-mail et WhatsApp, réseaux sociaux, hébergement et vos droits.",
              "Privacy and cookies on the GARDD-MALI website: a static site with no cookies or tracking, email and WhatsApp links, social media, hosting and your rights."), body)


BUILDERS = {"home": home, "about": about, "programmes": programmes, "results": results,
            "publications": publications, "events": events, "partner": partner, "support": support, "contact": contact,
            "legal": legal_notice, "privacy": privacy}

SITEMAP_LASTMOD = {
    "home": "2026-12-28",
    "about": "2026-12-27",
    "results": "2026-12-28",
    "publications": "2026-12-27",
    "legal": "2026-12-27",
}

def write_sitemap(root):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key, fr, en in PAIRS:
        fr_url, en_url = public_url(fr), public_url(en)
        nl_url = public_url(NL_FILES[key]) if key in NL_FILES else None
        es_url = public_url(ES_FILES[key]) if key in ES_FILES else None
        urls = [fr_url, en_url]
        if nl_url:
            urls.append(nl_url)
        if es_url:
            urls.append(es_url)
        for url in urls:
            lines.append("  <url>")
            lines.append(f"    <loc>{url}</loc>")
            if key in SITEMAP_LASTMOD:
                lines.append(f"    <lastmod>{SITEMAP_LASTMOD[key]}</lastmod>")
            lines.append(f'    <xhtml:link rel="alternate" hreflang="fr" href="{fr_url}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{en_url}"/>')
            if nl_url:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="nl" href="{nl_url}"/>')
            if es_url:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="es" href="{es_url}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{fr_url}"/>')
            lines.append("  </url>")
    lines.append("</urlset>")
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

def write_robots(root):
    with open(os.path.join(root, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n")

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(root, "en"), exist_ok=True)
    os.makedirs(os.path.join(root, "nl"), exist_ok=True)
    os.makedirs(os.path.join(root, "es"), exist_ok=True)
    os.makedirs(os.path.join(root, "assets"), exist_ok=True)
    count = 0
    for key, fr, en in PAIRS:
        targets = [("fr", fr), ("en", en)]
        if key in NL_FILES:
            targets.append(("nl", NL_FILES[key]))
        if key in ES_FILES:
            targets.append(("es", ES_FILES[key]))
        for lang, path in targets:
            title, desc, body = BUILDERS[key](lang)
            with open(os.path.join(root, path), "w", encoding="utf-8") as f:
                f.write(layout(lang, key, title, desc, body))
            count += 1
    open(os.path.join(root, ".nojekyll"), "w").close()
    write_sitemap(root)
    write_robots(root)
    print("built", count, "pages")

if __name__ == "__main__":
    main()
