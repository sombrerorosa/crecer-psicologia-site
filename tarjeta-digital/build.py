#!/usr/bin/env python3
"""Genera las dos tarjetas digitales de Crecer Psicología.

Escribe directo en site/public/tarjeta/ del proyecto Astro (../site desde acá),
que es lo que Cloudflare Pages sirve en /tarjeta/ — no hace falta copiar nada
a mano después de correr este script.

Salida:
  ../site/public/tarjeta/index.html                  (tarjeta del Instituto)
  ../site/public/tarjeta/patricia-ramirez/index.html  (tarjeta de la Lic. Patricia Ramírez)
  ../site/public/tarjeta/contactos/*.vcf
  _fuentes/og-*.html y _fuentes/compartir-*.html (se convierten a PNG con render_imagenes.sh)

Uso: python3 build.py
Para cambiar un dato, editá TARJETAS y volvé a correrlo.
"""
import html
import os
from urllib.parse import quote


AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(AQUI, '..', 'site', 'public', 'tarjeta')
FUENTES = os.path.join(AQUI, '_fuentes')
DOMINIO = 'https://crecerpsicologia.com.ar'
INSTAGRAM = 'crecerpsicologia.ar'

TARJETAS = [
    {
        'slug': 'instituto',
        'ruta': '/tarjeta/',
        'titulo_h1': 'Crecer <em>Psicología</em>',
        'nombre': 'Crecer Psicología',
        'rol': 'Instituto de psicología online',
        'bajada': 'Un espacio para crecer a tu ritmo.',
        'descripcion': 'Psicología online para adultos y parejas. La primera consulta es informativa y sin compromiso.',
        'whatsapp': '5491132950452',
        'whatsapp_visible': '11 3295-0452',
        'mensaje': 'Hola, vi la tarjeta de Crecer Psicología y quisiera coordinar una primera consulta.',
        'avatar': 'simbolo',
        'compartir_texto': 'Crecer Psicología · psicología online para adultos y parejas.',
        'vcard': {
            'fn': 'Crecer Psicología', 'n': ';Crecer Psicología;;;', 'org': 'Crecer Psicología',
            'title': 'Instituto de psicología online',
        },
        'archivo_vcf': 'crecer-psicologia.vcf',
        'og_titulo': 'Crecer Psicología',
        'og_sub': 'Psicología online para adultos y parejas',
    },
    {
        'slug': 'patricia-ramirez',
        'ruta': '/tarjeta/patricia-ramirez/',
        'titulo_h1': 'Patricia <em>Ramírez</em>',
        'nombre': 'Lic. Patricia Ramírez',
        'rol': 'Licenciada en Psicología',
        'bajada': 'Psicología online en Crecer Psicología.',
        'descripcion': 'Psicología online para adultos y parejas. La primera consulta es informativa y sin compromiso.',
        'whatsapp': '5491131796972',
        'whatsapp_visible': '11 3179-6972',
        'mensaje': 'Hola Patricia, recibí tu tarjeta y quisiera coordinar una primera consulta.',
        'avatar': 'foto',
        'iniciales': 'PR',
        'foto': 'patricia-ramirez.jpg',
        'compartir_texto': 'Lic. Patricia Ramírez · psicología online en Crecer Psicología.',
        'vcard': {
            'fn': 'Lic. Patricia Ramírez', 'n': 'Ramírez;Patricia;;Lic.;', 'org': 'Crecer Psicología',
            'title': 'Licenciada en Psicología',
        },
        'archivo_vcf': 'patricia-ramirez.vcf',
        'og_titulo': 'Lic. Patricia Ramírez',
        'og_sub': 'Psicología online · Crecer Psicología',
    },
]

WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.27-1.38a9.9 9.9 0 0 0 4.77 1.22h.01c5.46 0 9.91-4.45 9.91-9.91A9.84 9.84 0 0 0 12.04 2Zm0 18.15h-.01a8.2 8.2 0 0 1-4.18-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24a8.2 8.2 0 0 1 8.23 8.25c0 4.54-3.7 8.23-8.24 8.23Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-2-1.23-.74-.66-1.24-1.47-1.38-1.72-.15-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.12-.15.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.42h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>')
GUARDAR_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="3.6"/><path d="M5 20c.6-3.6 3.4-5.6 7-5.6s6.4 2 7 5.6"/></svg>')
COMPARTIR_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3.5M7.5 8 12 3.5 16.5 8"/><path d="M5 12.5V19a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 19v-6.5"/></svg>')

FUENTES_CSS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
               '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
               '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:wght@400;500&display=swap" rel="stylesheet">')

GTM_HEAD = ('''<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
  new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  })(window,document,'script','dataLayer','GTM-KNQ37RW');</script>''')
GTM_BODY = ('''<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KNQ37RW"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>''')


def e(s):
    return html.escape(s, quote=True)


def url_tarjeta(t, qr=False):
    u = DOMINIO + t['ruta']
    return u + ('?utm_source=qr&utm_medium=tarjeta&utm_campaign=' + t['slug'] if qr else '')


def avatar(t):
    if t['avatar'] == 'simbolo':
        return '<div class="avatar blanco"><img class="simbolo" src="/tarjeta/assets/crecer-simbolo-positivo.svg" alt="" style="position:static;width:72px;height:auto"></div>'
    # Si /tarjeta/assets/<foto> existe se ve la foto; si no, quedan las iniciales.
    return ('<div class="avatar"><span class="mono">%s</span>'
            '<img src="/tarjeta/assets/%s" alt="Foto de %s" onerror="this.remove()"></div>'
            % (e(t['iniciales']), e(t['foto']), e(t['nombre'])))


def pagina(t):
    wa = 'https://wa.me/%s?text=%s' % (t['whatsapp'], quote(t['mensaje']))
    titulo = '%s · %s' % (t['nombre'], t['rol'])
    og_img = '%s/tarjeta/assets/og-%s.png' % (DOMINIO, t['slug'])
    canonica = url_tarjeta(t)
    ld = ('{"@context":"https://schema.org","@type":"%s","name":"%s","url":"%s","telephone":"+%s","sameAs":["https://www.instagram.com/%s/"]%s}'
          % ('Person' if t['slug'] != 'instituto' else 'MedicalOrganization', t['nombre'], canonica, t['whatsapp'], INSTAGRAM,
             ',"worksFor":{"@type":"Organization","name":"Crecer Psicología","url":"%s"}' % DOMINIO if t['slug'] != 'instituto' else ''))
    return f'''<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(t['descripcion'])}">
<meta name="theme-color" content="#F6F1EE">
<link rel="canonical" href="{canonica}">
<link rel="icon" type="image/png" sizes="32x32" href="/tarjeta/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/tarjeta/assets/favicon-180.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_AR">
<meta property="og:site_name" content="Crecer Psicología">
<meta property="og:title" content="{e(t['og_titulo'])} · {e(t['og_sub'])}">
<meta property="og:description" content="{e(t['descripcion'])}">
<meta property="og:url" content="{canonica}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['og_titulo'])}, {e(t['og_sub'])}">
<meta name="twitter:card" content="summary_large_image">
{FUENTES_CSS}
<link rel="stylesheet" href="/tarjeta/assets/tarjeta.css">
<script type="application/ld+json">{ld}</script>
{GTM_HEAD}
</head>
<body data-tarjeta="{t['slug']}">
{GTM_BODY}
<main class="tarjeta">
  <a href="{DOMINIO}/" aria-label="Crecer Psicología, ir al sitio"><img class="marca" src="/tarjeta/assets/crecer-horizontal-positivo.svg" alt="Crecer Psicología" width="176" height="60"></a>

  <header class="perfil">
    {avatar(t)}
    <p class="rol">{e(t['rol'])}</p>
    <h1>{t['titulo_h1']}</h1>
    <p class="bajada">{e(t['bajada'])}</p>
  </header>

  <nav class="acciones" aria-label="Contacto">
    <a class="btn primario" href="{e(wa)}" data-accion="whatsapp" rel="noopener">{WA_SVG}<span>Escribir por WhatsApp</span></a>
    <div class="par">
      <a class="btn secundario" href="/tarjeta/contactos/{t['archivo_vcf']}" download data-accion="guardar_contacto">{GUARDAR_SVG}<span>Guardar contacto</span></a>
      <button class="btn secundario" type="button" id="compartir" data-accion="compartir" data-texto="{e(t['compartir_texto'])}">{COMPARTIR_SVG}<span>Compartir</span></button>
    </div>
  </nav>

  <dl class="datos">
    <div class="dato"><dt>Modalidad</dt><dd>Online, desde donde estés</dd></div>
    <div class="dato"><dt>Para</dt><dd>Adultos y parejas</dd></div>
    <div class="dato"><dt>WhatsApp</dt><dd><a href="{e(wa)}" data-accion="whatsapp_dato" rel="noopener">{e(t['whatsapp_visible'])}</a></dd></div>
    <div class="dato"><dt>Sitio</dt><dd><a href="{DOMINIO}/" data-accion="sitio">crecerpsicologia.com.ar</a></dd></div>
    <div class="dato"><dt>Instagram</dt><dd><a href="https://www.instagram.com/{INSTAGRAM}/" data-accion="instagram" rel="noopener">@{INSTAGRAM}</a></dd></div>
  </dl>


  <footer class="pie">
    <p>La primera consulta es informativa y sin compromiso.</p>
  </footer>
</main>
<script src="/tarjeta/assets/tarjeta.js" defer></script>
</body>
</html>
'''


def vcf(t):
    v = t['vcard']
    lineas = [
        'BEGIN:VCARD', 'VERSION:3.0',
        'FN:' + v['fn'], 'N:' + v['n'],
        'ORG:' + v['org'], 'TITLE:' + v['title'],
        'TEL;TYPE=CELL,VOICE,pref:+' + t['whatsapp'],
        'URL:' + url_tarjeta(t),
        'X-SOCIALPROFILE;TYPE=instagram:https://www.instagram.com/%s/' % INSTAGRAM,
        'NOTE:Psicología online para adultos y parejas.',
        'END:VCARD',
    ]
    return '\r\n'.join(lineas) + '\r\n'


def og_html(t):
    # 1200x630, para la vista previa del link en WhatsApp.
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8">{FUENTES_CSS}
<style>
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#F6F1EE;font-family:'DM Sans',sans-serif;color:#142531;position:relative;overflow:hidden}}
.blob{{position:absolute;right:-120px;top:-140px;width:640px;height:640px;border-radius:50%;background:#E9DAD5}}
.blob2{{position:absolute;right:150px;bottom:-190px;width:380px;height:380px;border-radius:50%;background:#CDAEAE;opacity:.55}}
.simbolo{{position:absolute;right:120px;top:130px;width:330px}}
.txt{{position:absolute;left:84px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center;gap:18px}}
.logo{{width:250px;margin-bottom:26px}}
.rol{{font-size:22px;letter-spacing:.18em;text-transform:uppercase;color:#8A5F61;font-weight:500}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:84px;line-height:1.02;letter-spacing:0}}
.sub{{font-size:30px;color:#354752}}
</style></head><body>
<div class="blob"></div><div class="blob2"></div>
<img class="simbolo" src="../site/tarjeta/assets/crecer-simbolo-positivo.svg" alt="">
<div class="txt">
<img class="logo" src="../site/tarjeta/assets/crecer-horizontal-positivo.svg" alt="">
<p class="rol">{e(t['rol'])}</p>
<h1>{t['titulo_h1'].replace('<em>', '<em style="font-style:italic;color:#8A5F61">')}</h1>
<p class="sub">{e(t['og_sub'])}</p>
</div></body></html>'''


def compartir_html(t):
    # 1080x1350, para estados de WhatsApp e Instagram.
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8">{FUENTES_CSS}
<style>
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:#F6F1EE;font-family:'DM Sans',sans-serif;color:#142531;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:110px 90px 120px;text-align:center}}
.b1{{position:absolute;right:-220px;top:-220px;width:700px;height:700px;border-radius:50%;background:#E9DAD5}}
.b2{{position:absolute;left:-200px;bottom:-240px;width:640px;height:640px;border-radius:50%;background:#E9DAD5}}
.logo{{position:relative;width:440px}}
.centro{{position:relative;display:flex;flex-direction:column;align-items:center}}
.rol{{font-size:28px;letter-spacing:.2em;text-transform:uppercase;color:#8A5F61;font-weight:500}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:124px;line-height:1.03;letter-spacing:0;margin-top:24px}}
.sub{{font-size:40px;color:#354752;margin-top:28px;max-width:780px;line-height:1.35}}
.pie{{position:relative;display:flex;flex-direction:column;align-items:center;gap:26px}}
.pill{{background:#8A5F61;color:#FFFFFF;font-weight:500;font-size:40px;padding:30px 64px;border-radius:999px}}
.num{{font-size:36px;color:#142531}}
.web{{font-size:28px;color:#354752;letter-spacing:.02em}}
</style></head><body>
<div class="b1"></div><div class="b2"></div>
<img class="logo" src="../site/tarjeta/assets/crecer-horizontal-positivo.svg" alt="">
<div class="centro">
<p class="rol">{e(t['rol'])}</p>
<h1>{t['titulo_h1'].replace('<em>', '<em style="font-style:italic;color:#8A5F61">')}</h1>
<p class="sub">{e(t['bajada'])}</p>
</div>
<div class="pie">
<div class="pill">Escribinos por WhatsApp</div>
<p class="num">{e(t['whatsapp_visible'])}</p>
<p class="web">crecerpsicologia.com.ar</p>
</div>
</body></html>'''


def main():
    os.makedirs(FUENTES, exist_ok=True)
    os.makedirs(os.path.join(SITE, 'assets'), exist_ok=True)
    os.makedirs(os.path.join(SITE, 'contactos'), exist_ok=True)
    for t in TARJETAS:
        destino = os.path.join(SITE, 'index.html') if t['slug'] == 'instituto' else os.path.join(SITE, t['slug'], 'index.html')
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, 'w', encoding='utf-8') as f:
            f.write(pagina(t))
        with open(os.path.join(SITE, 'contactos', t['archivo_vcf']), 'w', encoding='utf-8', newline='') as f:
            f.write(vcf(t))
        with open(os.path.join(FUENTES, 'og-%s.html' % t['slug']), 'w', encoding='utf-8') as f:
            f.write(og_html(t))
        with open(os.path.join(FUENTES, 'compartir-%s.html' % t['slug']), 'w', encoding='utf-8') as f:
            f.write(compartir_html(t))
        print('ok', t['slug'])


if __name__ == '__main__':
    main()
