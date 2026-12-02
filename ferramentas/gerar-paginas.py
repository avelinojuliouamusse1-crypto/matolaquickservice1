import os, sys
OUT = sys.argv[1]

def S(paths, extra=''):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{paths}</svg>'

IC = {
 'arrow': S('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 'chev': S('<path d="m6 9 6 6 6-6"/>'),
 'phone': S('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
 'mail': S('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
 'pin': S('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
 'clock': S('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
 'check': S('<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>'),
 'ok': S('<path d="M20 6 9 17l-5-5"/>', ' stroke-width="3"'),
 'truck': S('<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>'),
 'box': S('<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>'),
 'route': S('<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/>'),
 'shield': S('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
 'chat': S('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'),
 'flex': S('<path d="M17 1l4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>'),
 'doc': S('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>'),
 'users': S('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>'),
 'cal': S('<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>'),
 'ruler': S('<path d="M21.3 8.7 8.7 21.3a1 1 0 0 1-1.4 0l-4.6-4.6a1 1 0 0 1 0-1.4L15.3 2.7a1 1 0 0 1 1.4 0l4.6 4.6a1 1 0 0 1 0 1.4z"/><path d="m7.5 10.5 2 2M10.5 7.5l2 2M13.5 4.5l2 2M4.5 13.5l2 2"/>'),
 'cube': S('<path d="M21 16V8l-9-5-9 5v8l9 5z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>'),
 'tool': S('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>'),
 'play': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15a1 1 0 0 0 1.5.9l12-7.5a1 1 0 0 0 0-1.8l-12-7.5A1 1 0 0 0 7 4.5z"/></svg>',
 'quote': '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M10 8c-4 2-6 5.5-6 10v6h8v-8H8c0-3 1.5-5 4-6.5zm14 0c-4 2-6 5.5-6 10v6h8v-8h-4c0-3 1.5-5 4-6.5z"/></svg>',
 'heart': S('<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z"/>'),
 'tag': S('<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>'),
 'home': S('<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>'),
 'building': S('<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>'),
 'bolt': S('<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>'),
 'gear': S('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'),
 'download': S('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>'),
 'hand': S('<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 7.1-.9l.5.3a2 2 0 0 0 1.4.3L21 4"/><path d="m21 3 1 11h-2M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8"/>'),
 'store': S('<path d="M3 9 4.5 3h15L21 9M3 9v11a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1V9M3 9h18M9 21v-6h6v6"/>'),
 'star': S('<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>'),
 'globe': S('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'),
 'warehouse': S('<path d="M22 8.4V20a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V8.4a1 1 0 0 1 .6-.9l9-4.5a1 1 0 0 1 .8 0l9 4.5a1 1 0 0 1 .6.9z"/><path d="M6 21V11h12v10M6 15h12M6 18h12"/>'),
 'search': S('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'),
 'wa': '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5.1 9.9 10 5.2 16 5.2s10.9 4.7 10.9 10.6S22 26.4 16 26.4zm6-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.3-.2-.3 0-.5.1-.7l.5-.6.3-.5c.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.6.2 2.2.1.7-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.7-.4z"/></svg>',
 'fb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8.5V6.6c0-.9.6-1.1 1-1.1h2.6V1.5L14 1.5c-4 0-4.8 2.9-4.8 4.8v2.2H6.8v4.1h2.4V22.5H14V12.6h3.2l.4-4.1z"/></svg>',
 'ig': S('<rect x="2" y="2" width="20" height="20" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.4" r=".8" fill="currentColor"/>'),
}

FB = '#'  # [A PREENCHER: link oficial do Facebook]
IGL = '#' # [A PREENCHER: link oficial do Instagram]

DIVS = [
  ('mobiliario.html', 'obra-cozinha-preta', 'Mobiliário & Interiores', 'Cozinhas, salas, quartos e roupeiros por medida'),
  ('eletrodomesticos.html', 'eletro-grupo', 'Eletrodomésticos', 'Fornos, placas, frio, lavagem, imagem e som'),
  ('institucional.html', 'escritorio-open', 'Escritório & Institucional', 'Mobiliário de escritório, EPI e fornecimento a projectos'),
  ('logistica.html', 'camiao-vermelho', 'Logística & Transporte', 'Transporte, distribuição e apoio a projectos'),
  ('pecas.html', 'pecas-card', 'Peças & Acessórios Auto', 'Suspensão, travões, filtros e muito mais'),
]

def head(title, desc, page, wa_msg):
    return f'''<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#E31E24">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Matola Quick Service">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/og-mqs.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700&family=Plus+Jakarta+Sans:wght@600;700&family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700;6..12,800;6..12,900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=6">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","name":"Matola Quick Service, LDA","alternateName":"MQS","foundingDate":"2022","telephone":"+258843113110","email":"mqs@matolaquickservice.co.mz","url":"https://matolaquickservice.co.mz","address":{{"@type":"PostalAddress","streetAddress":"Av./Rua 05 de Fevereiro, Bairro Matola G, C700, 2253","addressLocality":"Matola","addressCountry":"MZ"}}}}
</script>
</head>
<body data-page="{page}" data-wa="{wa_msg}">
<a class="skip" href="#conteudo">Saltar para o conteúdo</a>
'''

def header(active):
    def cur(p): return ' aria-current="page"' if p == active else ''
    mega = ''.join(f'<a href="{h}"><img src="assets/img/{i}.webp" alt="" loading="lazy"><div><b>{t}</b><span>{d}</span></div></a>' for h, i, t, d in DIVS)
    sol_cur = ' style="color:var(--red)"' if active in [d[0] for d in DIVS] else ''
    return f'''<div class="promo" data-id="fim-ano-2026" data-end="2026-12-31">
  <div class="wrap"><span class="tag">Promoção</span><span><b>Campanha de Fim de Ano:</b> condições especiais em cozinhas por medida até 31/12 <span class="fill">[A PREENCHER: confirmar]</span></span><a href="destaques.html#promo-cozinhas">Saber mais</a></div>
  <button class="promo__close" aria-label="Fechar aviso">&times;</button>
</div>
<header class="header">
  <div class="wrap header__bar">
    <a class="logo" href="index.html" aria-label="MQS — Matola Quick Service, página inicial"><b>MQS</b><small>Matola Quick Service</small></a>
    <nav class="nav" aria-label="Menu principal">
      <a href="index.html"{cur("index.html")}>Início</a>
      <a href="sobre.html"{cur("sobre.html")}>Sobre</a>
      <div class="nav__drop">
        <button type="button" aria-expanded="false" aria-haspopup="true"{sol_cur}>Soluções {IC["chev"]}</button>
        <div class="mega">{mega}<a class="mega__all" href="index.html#solucoes">Ver todas as soluções</a></div>
      </div>
      <a href="projectos.html"{cur("projectos.html")}>Projectos</a>
      <a href="destaques.html"{cur("destaques.html")}>Destaques</a>
      <a href="contacto.html"{cur("contacto.html")}>Contacto</a>
      <div class="nav__mobile-extra">
        <a class="btn btn--red" href="contacto.html#orcamento">Peça orçamento</a>
        <a class="btn btn--wa" data-wa-link href="#">{IC["wa"]} WhatsApp</a>
      </div>
    </nav>
    <div class="social-mini">
      <a href="{FB}" aria-label="Facebook da MQS" target="_blank" rel="noopener">{IC["fb"]}</a>
      <a href="{IGL}" aria-label="Instagram da MQS" target="_blank" rel="noopener">{IC["ig"]}</a>
    </div>
    <div class="lang" aria-label="Idioma"><a href="{active}" aria-current="true" hreflang="pt">PT</a><a href="en/{active}" hreflang="en" lang="en">EN</a></div>
    <a class="btn btn--red btn--sm header__cta" href="contacto.html#orcamento">Peça orçamento</a>
    <button class="burger" type="button" aria-label="Abrir menu" aria-expanded="false"><span></span></button>
  </div>
</header>
<main id="conteudo">
'''

def footer():
    divs = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, i, t, d in DIVS)
    return f'''</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="logo logo--light" href="index.html"><b>MQS</b><small>Matola Quick Service, LDA</small></a>
        <p>Qualidade, confiança e soluções à sua medida. Desde 2022 a servir famílias, empresas, organizações e projectos em Moçambique.</p>
        <div class="social-mini">
          <a href="{FB}" aria-label="Facebook" target="_blank" rel="noopener">{IC["fb"]}</a>
          <a href="{IGL}" aria-label="Instagram" target="_blank" rel="noopener">{IC["ig"]}</a>
          <a href="#" data-wa-link aria-label="WhatsApp">{IC["wa"]}</a>
        </div>
        <a class="footer__b2b" href="institucional.html#fornecedor">{IC["hand"]} Seja nosso cliente institucional</a>
      </div>
      <div><h4>Soluções</h4><ul>{divs}</ul></div>
      <div><h4>Empresa</h4><ul>
        <li><a href="sobre.html">Sobre nós</a></li><li><a href="projectos.html">Projectos</a></li>
        <li><a href="destaques.html">Destaques</a></li><li><a href="contacto.html#catalogo">Catálogos</a></li>
        <li><a href="institucional.html#fornecedor">Registo de fornecedor</a></li><li><a href="contacto.html">Contacto</a></li></ul></div>
      <div><h4>Contacto</h4><ul class="footer__contact">
        <li><small>Telefone / WhatsApp</small><a href="tel:+258843113110"><b>+258 84 311 3110</b></a></li>
        <li><small>Comercial — Eulália Arlete</small><a href="tel:+258870411411"><b>+258 87 041 1411</b></a></li>
        <li><small>Email</small><a href="mailto:mqs@matolaquickservice.co.mz"><b>mqs@matolaquickservice.co.mz</b></a></li>
        <li><small>Morada</small><b>Av./Rua 05 de Fevereiro, Bairro Matola G / C700, 2253</b></li>
        <li><small>Horário</small><b>Seg–Sex 8h–17h · Sáb 8h–12h</b></li></ul></div>
    </div>
    <div class="footer__bottom">
      <span>© <span data-year>2026</span> Matola Quick Service, LDA. Todos os direitos reservados.</span>
      <nav><a href="privacidade.html">Política de privacidade</a><a href="privacidade.html#cookies">Cookies</a><a href="privacidade.html#termos">Termos de uso</a></nav>
    </div>
  </div>
</footer>
<div class="wa-float">
  <div class="wa-float__tip">Fale connosco no WhatsApp<small>Resposta rápida</small></div>
  <a class="wa-float__btn" href="#" data-wa-link aria-label="Falar com a MQS no WhatsApp">{IC["wa"]}</a>
</div>
<div class="cookies" hidden role="dialog" aria-label="Aviso de cookies">
  <p><b>Usamos cookies</b> para medir visitas e melhorar o site. Pode aceitar ou recusar — o site funciona na mesma. <a href="privacidade.html#cookies">Saber mais</a></p>
  <div class="btn-row"><button class="btn btn--red btn--sm" data-cookies="sim">Aceitar</button><button class="btn btn--line btn--sm" data-cookies="nao">Recusar</button></div>
</div>
<script src="assets/js/main.js?v=6" defer></script>
</body>
</html>
'''

def showroom_cozinha(grey=False):
    return f'''<section class="section{' section--grey' if grey else ''}"><div class="wrap split showroom-k">
  <div class="split__img reveal"><img src="assets/img/cozinha-showroom.webp" alt="Cozinha em exposição no showroom MQS na Matola" loading="lazy">
    <div class="split__float"><b>Showroom</b><span>Em exposição na Matola</span></div></div>
  <div class="reveal">
    <span class="eyebrow">Venha ver ao vivo</span>
    <h2>A cozinha do nosso showroom</h2>
    <p class="lead">Lacado vermelho e branco, ilha em preto brilhante, colunas de encastre e iluminação embutida — produzida na nossa fábrica e montada pela nossa equipa.</p>
    <ul class="checks">
      <li>{IC["check"]} Toque nos materiais, acabamentos e ferragens</li>
      <li>{IC["check"]} Adaptamos cores, medidas e layout à sua casa</li>
      <li>{IC["check"]} Projecto 3D e orçamento sem compromisso</li>
    </ul>
    <div class="btn-row"><a class="btn btn--red" href="contacto.html?servico=INT&amp;linha=Cozinha como a do showroom#orcamento">Quero uma cozinha assim {IC["arrow"]}</a><a class="btn btn--dark" href="https://www.google.com/maps/search/?api=1&amp;query=Matola+Quick+Service+Matola" target="_blank" rel="noopener">{IC["pin"]} Como chegar</a></div>
  </div>
</div></section>'''

def phero(img, eyebrow, title, text, crumbs, buttons, red=False, video=None):
    cr = ' <span aria-hidden="true">/</span> '.join(crumbs)
    media = f'<video src="assets/video/{video}" poster="assets/img/{img}.webp" autoplay muted loop playsinline data-autoplay></video>' if video else f'<img src="assets/img/{img}.webp" alt="">'
    return f'''<section class="phero{' phero--red' if red else ''}">
  <div class="phero__media">{media}</div>
  <div class="wrap"><div class="phero__inner">
    <nav class="crumbs" aria-label="Caminho">{cr}</nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p>{text}</p>
    <div class="btn-row">{buttons}</div>
  </div></div>
</section>
'''

def btn_quote(serv, label='Pedir orçamento'):
    return f'<a class="btn btn--red" href="contacto.html?servico={serv}#orcamento">{label} {IC["arrow"]}</a>'

def btn_wa(label='WhatsApp', msg=None, cls='btn--ghost'):
    m = f' data-wa-link="{msg}"' if msg else ' data-wa-link'
    return f'<a class="btn {cls}" href="#"{m}>{IC["wa"]} {label}</a>'

def cta(title='Tem um projecto em mente?', text='Envie-nos o seu pedido — respondemos em 24 horas úteis com uma proposta clara.', serv='INT'):
    return f'''<section class="section--tight"><div class="wrap"><div class="cta reveal">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btn-row">{btn_quote(serv)}{btn_wa('WhatsApp', cls='btn--wa')}</div>
</div></div></section>
'''

# ---------- Formulário ----------
def F(label, name, typ='text', req=False, ph='', full=False, opts=None, help=''):
    r = ' required' if req else ''
    star = ' <i>*</i>' if req else ''
    fid = f'f-{name}'
    if typ == 'select':
        o = ''.join(f'<option value="{v}">{t}</option>' for v, t in opts)
        inp = f'<select id="{fid}" name="{name}"{r}>{o}</select>'
    elif typ == 'textarea':
        inp = f'<textarea id="{fid}" name="{name}" placeholder="{ph}"{r}></textarea>'
    elif typ == 'file':
        inp = f'<input id="{fid}" type="file" name="{name}" accept=".jpg,.jpeg,.png,.pdf" multiple>'
    else:
        inp = f'<input id="{fid}" type="{typ}" name="{name}" placeholder="{ph}"{r}>'
    h = f'<small>{help}</small>' if help else ''
    return f'<div class="field{" field--full" if full else ""}"><label for="{fid}">{label}{star}</label>{inp}{h}<span class="err">Preencha este campo.</span></div>'

def yesno(): return [('', 'Seleccione'), ('Sim', 'Sim'), ('Não', 'Não')]

def quote_form(default='INT', fixed=False, title='Peça o seu orçamento', text='Preencha o formulário com o seu projecto ou necessidade. Recebe uma referência do pedido e a nossa resposta em até 24 horas úteis.'):
    servs = [('INT', 'Mobiliário por medida & Interiores'), ('ELE', 'Eletrodomésticos & Equipamentos'), ('ESC', 'Escritório & Institucional'), ('LOG', 'Logística & Transporte'), ('PEC', 'Peças & Acessórios Auto'), ('FOR', 'Registo de fornecedor / Apresentação')]
    if fixed:
        lab = dict(servs)[default]
        sel = f'<input type="hidden" name="servico" value="{default}"><div class="field field--full"><label>Serviço</label><input type="text" value="{lab}" disabled></div>'
    else:
        o = ''.join(f'<option value="{v}"{" selected" if v == default else ""}>{t}</option>' for v, t in servs)
        sel = f'<div class="field field--full"><label for="f-servico">Que serviço procura? <i>*</i></label><select id="f-servico" name="servico" required>{o}</select></div>'
    cond = f'''
  <div class="cond" data-for="INT"><p class="form__group-title">Detalhes do projecto</p>
    {F('Ambiente', 'ambiente', 'select', opts=[('', 'Seleccione'), ('Cozinha', 'Cozinha'), ('Sala', 'Sala'), ('Quarto / Roupeiro', 'Quarto / Roupeiro'), ('Hall / Aparadores', 'Hall / Aparadores'), ('Escritório em casa', 'Escritório em casa'), ('Outro', 'Outro')])}
    {F('Medidas aproximadas', 'medidas', ph='Ex.: parede 3,2 m x 2,6 m')}
    {F('Orçamento previsto', 'orcamento_previsto', 'select', opts=[('', 'Prefiro não dizer'), ('ate-100k', 'Até 100.000 MZN'), ('100-300k', '100.000 – 300.000 MZN'), ('300-600k', '300.000 – 600.000 MZN'), ('600k-mais', 'Mais de 600.000 MZN')])}
    {F('Pretende visita técnica?', 'visita', 'select', opts=yesno())}
  </div>
  <div class="cond" data-for="ELE ESC"><p class="form__group-title">Detalhes do pedido</p>
    {F('Produto(s)', 'produtos', ph='Ex.: 2 fornos de encastre, 10 cadeiras')}
    {F('Quantidade', 'quantidade', 'number', ph='Ex.: 10')}
    {F('Nome da empresa (se aplicável)', 'empresa', ph='Opcional')}
    {F('Prazo pretendido', 'prazo', 'date')}
  </div>
  <div class="cond" data-for="LOG"><p class="form__group-title">Dados do transporte</p>
    {F('Tipo de serviço', 'tipo_transporte', 'select', opts=[('Pontual', 'Pontual'), ('Contrato', 'Mediante contrato'), ('Projecto', 'Apoio a projecto / evento')])}
    {F('Tipo de carga', 'carga', ph='Ex.: equipamentos, materiais, mobiliário')}
    {F('Origem', 'origem_carga', ph='Cidade / local de recolha')}
    {F('Destino', 'destino', ph='Cidade / local de entrega')}
    {F('Peso / volume aproximado', 'peso', ph='Ex.: 3 toneladas / 20 m³')}
    {F('Data pretendida', 'data_transporte', 'date')}
    {F('Precisa de carga/descarga?', 'carga_descarga', 'select', opts=yesno())}
    {F('Documentos exigidos', 'documentos', ph='Guia de entrega, comprovativo…')}
  </div>
  <div class="cond" data-for="PEC"><p class="form__group-title">Dados da viatura</p>
    {F('Marca', 'marca', ph='Ex.: Toyota')}
    {F('Modelo', 'modelo', ph='Ex.: Hilux')}
    {F('Ano', 'ano', 'number', ph='Ex.: 2018')}
    {F('Peça / categoria', 'peca', ph='Ex.: amortecedores dianteiros')}
    {F('Nº de chassis (VIN)', 'vin', ph='Opcional — ajuda a acertar a peça', full=True)}
  </div>
  <div class="cond" data-for="FOR"><p class="form__group-title">Dados da organização</p>
    {F('Organização', 'organizacao', ph='Empresa, ONG ou instituição')}
    {F('Departamento / cargo', 'cargo', ph='Ex.: Procurement')}
    {F('Pedido', 'pedido_for', 'select', opts=[('Reunião de apresentação', 'Reunião de apresentação'), ('Documentação da empresa', 'Documentação da empresa'), ('Pedido de cotação', 'Pedido de cotação'), ('Registo como fornecedor', 'Registo como fornecedor')])}
    {F('Área de interesse', 'area', 'select', opts=[('Logística', 'Logística & Transporte'), ('Mobiliário', 'Mobiliário & Escritório'), ('Equipamentos', 'Equipamentos & EPI'), ('Várias', 'Várias áreas')])}
  </div>'''
    return f'''<div class="quote-box reveal" id="orcamento">
  <div class="quote-box__side">
    <span class="eyebrow">Orçamento</span>
    <h2>{title}</h2>
    <p>{text}</p>
    <ul>
      <li>{IC["clock"]} Resposta em até 24 horas úteis</li>
      <li>{IC["ruler"]} Visita técnica e medição</li>
      <li>{IC["doc"]} Proposta clara, sem compromisso</li>
      <li>{IC["shield"]} Os seus dados ficam protegidos</li>
    </ul>
    <div class="btn-row"><a class="btn btn--white btn--sm" href="contacto.html#catalogo">{IC["download"]} Descarregar catálogo</a></div>
  </div>
  <div class="form">
    <form data-mqs-form="{default}" novalidate>
      <div class="form__grid">
        {sel}
        {F('Nome', 'nome', req=True, ph='O seu nome')}
        {F('Telefone / WhatsApp', 'telefone', 'tel', True, '+258 8X XXX XXXX')}
        {F('Email', 'email', 'email', ph='nome@exemplo.com')}
        {F('Localidade / Província', 'localidade', ph='Ex.: Matola, Maputo')}
        {cond}
        {F('Descrição do pedido', 'descricao', 'textarea', True, 'Conte-nos o que precisa: ambiente, medidas, referências, quantidades…', full=True)}
        {F('Fotos, planta ou documentos', 'anexos', 'file', full=True, help='JPG, PNG ou PDF · até 5 ficheiros · máx. 10 MB')}
        {F('Como nos conheceu?', 'conheceu', 'select', opts=[('', 'Seleccione'), ('Facebook', 'Facebook'), ('Instagram', 'Instagram'), ('Google', 'Google'), ('Recomendação', 'Recomendação'), ('Loja', 'Passei na loja'), ('Outro', 'Outro')])}
        <input type="hidden" name="origem">
        <div class="hp" aria-hidden="true"><label>Não preencher<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="field field--full"><label class="consent"><input type="checkbox" name="consentimento" required> <span>Aceito que a MQS use estes dados para responder ao meu pedido, conforme a <a href="privacidade.html">Política de Privacidade</a>. <i style="color:#FF6B6F;font-style:normal">*</i></span></label><span class="err">Precisa de aceitar para enviarmos o pedido.</span></div>
        <div class="form__actions">
          <button class="btn btn--red" type="submit">Enviar pedido {IC["arrow"]}</button>
          {btn_wa('Prefiro WhatsApp', cls='btn--ghost')}
        </div>
      </div>
    </form>
    <div class="success" role="status" aria-live="polite">
      <div class="success__ic">{IC["ok"]}</div>
      <h3>Pedido recebido!</h3>
      <p>Guarde a referência do seu pedido. Enviámos uma confirmação e vamos responder em até 24 horas úteis.</p>
      <div class="ref">MQS-0000</div>
      <div class="btn-row" style="justify-content:center"><a class="btn btn--wa" data-wa-success target="_blank" rel="noopener" href="#">{IC["wa"]} Continuar no WhatsApp</a><a class="btn btn--ghost" href="index.html">Voltar ao início</a></div>
    </div>
  </div>
</div>'''

def steps(items, dark=False):
    out = ''.join(f'<div class="step reveal"><div class="step__dot">{IC[ic]}</div><small>PASSO {i+1:02d}</small><h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(items))
    return f'<div class="steps">{out}</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def svc(ic, t, d): return f'<div class="svc reveal"><div class="svc__ic">{IC[ic]}</div><h3>{t}</h3><p>{d}</p></div>'

def prod(img, tag, text, serv, linha):
    return f'<article class="prod reveal"><div class="prod__img"><img src="assets/img/{img}.webp" alt="{tag}" loading="lazy"></div><span class="prod__tag">{tag}</span><div class="prod__body"><p>{text}</p><a href="contacto.html?servico={serv}&amp;linha={linha}#orcamento">Pedir orçamento →</a></div></article>'

def reel(video, poster, cat, title):
    return f'''<div class="reel reveal" tabindex="0" role="button" aria-label="Ver vídeo: {title}">
  <video src="assets/video/{video}.mp4" poster="assets/img/{poster}.webp" muted loop playsinline preload="none" data-name="{video}"></video>
  <span class="reel__play">{IC["play"]}</span>
  <div class="reel__cap"><small>{cat}</small><h3>{title}</h3></div>
</div>'''

REELS_NOVOS = [reel('obra-cozinha-branca', 'poster-obra-cozinha-branca', 'Cozinha · Obra real', 'Cozinha branca com vitrines'),
              reel('obra-casa-de-banho', 'poster-obra-casa-de-banho', 'Casa de banho · Obra real', 'Casa de banho com móvel suspenso'),
              reel('obra-sala-tv', 'poster-obra-sala-tv', 'Sala · Obra real', 'Parede de TV com móvel suspenso'),
              reel('obra-cozinha-l', 'poster-obra-cozinha-l', 'Cozinha · Obra real', 'Cozinha em L com ilha'),
              reel('obra-closet-branco', 'poster-obra-closet-branco', 'Quarto · Obra real', 'Closet branco por medida'),
              reel('obra-quarto-comoda', 'poster-obra-quarto-comoda', 'Quarto · Obra real', 'Cómoda e roupeiro lacados')]
REELS = (reel('projecto-cozinha-ilha', 'poster-projecto-cozinha-ilha', 'Cozinha · Obra real', 'Cozinha com ilha e bancada em pedra')
         + reel('projecto-closet', 'poster-projecto-closet', 'Quarto · Obra real', 'Closet com iluminação LED')
         + reel('projecto-salas-aula', 'poster-projecto-salas-aula', 'Institucional · Obra real', 'Mobiliário para salas de aula'))

def hl(img, typ, cls, date, title, text, link='destaques.html', until=None, idv=None):
    u = f' data-until="{until}"' if until else ''
    i = f' id="{idv}"' if idv else ''
    return f'''<article class="hl reveal" data-cat="{cls}"{u}{i}>
  <div class="hl__img"><img src="assets/img/{img}.webp" alt="" loading="lazy"><span class="hl__type hl__type--{cls}">{typ}</span></div>
  <div class="hl__body"><span class="hl__date">{IC["cal"]} {date}</span><h3>{title}</h3><p>{text}</p><a class="link-arrow" href="{link}">Ler mais {IC["arrow"]}</a></div>
</article>'''

HL_PROMO = hl('cozinha-showroom', 'Promoção', 'promocao', 'Válida até 31 Dez 2026', 'Campanha de Fim de Ano em cozinhas por medida', 'Projecto 3D sem custo e condições especiais para cozinhas encomendadas até ao fim do ano. <span class="fill">[A PREENCHER: condições reais]</span>', 'destaques.html#promo-cozinhas', '2026-12-31')
HL_SOCIAL = hl('sala-aula', 'Acção social', 'social', '<span class="fill">[A PREENCHER: data]</span>', 'Carteiras novas para escolas da comunidade', 'A MQS apoiou a renovação de salas de aula com mobiliário escolar produzido pela nossa equipa. <span class="fill">[A PREENCHER: escola e detalhes]</span>')
HL_EVENT = hl('loja-mqs', 'Evento', 'evento', '<span class="fill">[A PREENCHER: data]</span>', 'Dia Aberto no Showroom da Matola', 'Venha conhecer materiais, acabamentos e falar com os nossos projectistas. Café, ofertas e descontos no dia. <span class="fill">[A PREENCHER]</span>')
HL_NEWS = hl('camiao-estrada', 'Novidade', 'novidade', 'Novembro 2026', 'MQS reforça a área de Logística & Transporte', 'Transporte, recolha e distribuição para empresas, organizações e projectos — pontual ou mediante contrato.', 'logistica.html')

def instagram():
    imgs = ['obra-cozinha-preta', 'obra-sala-tv-larga', 'obra-tecto-falso', 'camiao-vermelho', 'obra-cozinha-ilha', 'obra-wc', 'obra-roupeiros-altos', 'eletro-grupo']
    return ''.join(f'<a href="{IGL}" target="_blank" rel="noopener" aria-label="Ver publicação no Instagram"><img src="assets/img/{i}.webp" alt="" loading="lazy"></a>' for i in imgs)

def write(name, html):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(html)
    print('ok', name)

# =============================================================== INÍCIO
quick = ''.join(f'<a href="{h}"><span><b class="n">{n:02d}</b><span>{t}<small>{d}</small></span></span>{IC["arrow"]}</a>' for n, (h, i, t, d) in enumerate(DIVS[:4], 1))
divcards = ''
for n, (h, img, t, d) in enumerate(DIVS, 1):
    chips = {1: ['Cozinhas', 'Roupeiros', 'Salas'], 2: ['Encastre', 'Frio', 'Som & TV'], 3: ['Escritório', 'EPI', 'Projectos'], 4: ['Pontual', 'Contrato', 'Projectos'], 5: ['Suspensão', 'Travões', 'Filtros']}[n]
    wide = ' div-card--wide' if n in (1, 4, 5) and n != 5 else ''
    wide = ' div-card--wide' if n in (1, 2) else ''
    divcards += f'''<a class="div-card{wide} reveal" href="{h}"><img src="assets/img/{img}.webp" alt="" loading="lazy"><span class="num">{n:02d}</span><span class="go">{IC["arrow"]}</span>
  <div class="div-card__body"><h3>{t}</h3><p>{d}.</p><div class="chips">{''.join(f'<span>{c}</span>' for c in chips)}</div></div></a>'''

proj_home = ''
for img, cat, title, place in [('obra-cozinha-preta', 'Mobiliário · Cozinha', 'Cozinha lacada preta com bancada em pedra', 'Matola · <span class="fill">[A PREENCHER: ano]</span>'),
                               ('sala-aula', 'Institucional', 'Mobiliário para salas de aula', '<span class="fill">[A PREENCHER: cliente / local]</span>'),
                               ('recepcao-balcao', 'Escritório', 'Balcão de recepção por medida', '<span class="fill">[A PREENCHER: cliente / local]</span>')]:
    proj_home += f'<a class="proj-card reveal" href="projectos.html"><div class="proj"><img src="assets/img/{img}.webp" alt="{title}" loading="lazy"><span class="badge-real">Obra real MQS</span></div><div class="proj__meta"><small>{cat}</small><h3>{title}</h3><p>{place}</p></div></a>'

CLIENTES = [('edm', 'Electricidade de Moçambique'), ('cfm', 'CFM — Portos e Caminhos de Ferro de Moçambique'), ('palma', 'Palma — Companhia de Seguros'), ('cimentos', 'Cimentos de Moçambique'), ('tropigalia', 'Tropigalia'), ('hisense', 'Hisense')]
MARCAS = [('samsung', 'Samsung'), ('lg', 'LG'), ('hisense', 'Hisense'), ('haier', 'Haier'), ('bosch', 'Bosch'), ('gree', 'Gree'), ('depoint', 'DePoint')]

index = head('MQS — Matola Quick Service | Mobiliário por medida, Eletrodomésticos, Logística e Peças Auto', 'Desde 2022 em Moçambique: mobiliário por medida e interiores, eletrodomésticos, mobiliário de escritório, logística e transporte, e peças auto. Peça o seu orçamento.', 'inicio', 'Olá MQS, vi o vosso site e gostaria de mais informações.') + header('index.html') + f'''
<section class="hero">
  <div class="hero__media"><video src="assets/video/hero-mqs.mp4" poster="assets/img/poster-hero.webp" autoplay muted loop playsinline data-autoplay></video></div>
  <div class="wrap hero__inner">
    <div>
      <h1>Soluções completas para a sua <em>casa</em>, empresa e projecto.</h1>
      <p>Mobiliário por medida, eletrodomésticos, equipamento de escritório, logística e peças auto — com fábrica própria e uma equipa dedicada do projecto à entrega.</p>
      <div class="btn-row">{btn_quote('INT')}<a class="btn btn--ghost" href="#solucoes">Ver soluções</a></div>
    </div>
  </div>
</section>

<section class="stats"><div class="wrap"><div class="stats__grid reveal">
  <div class="stat stat--dark"><b>2022</b><span>início das operações, com fábrica própria</span></div>
  <div class="stat"><b>1500<i>+</i></b><span>projectos entregues</span></div>
  <div class="stat"><b>1100<i>+</i></b><span>clientes directos</span></div>
  <div class="stat"><b>24<i>h</i></b><span>para responder ao seu pedido de orçamento</span></div>
</div></div></section>

<section class="section" id="solucoes"><div class="wrap">
  <div class="head"><div><span class="eyebrow">As nossas soluções</span><h2>Tudo o que precisa, num só parceiro</h2><p class="lead">Cinco áreas de negócio com a mesma promessa: qualidade, prazos cumpridos e acompanhamento do início ao fim.</p></div>{btn_quote('INT', 'Pedir orçamento')}</div>
  <div class="divs">{divcards}</div>
</div></section>
{showroom_cozinha(True)}

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Projectos</span><h2>Trabalho real, entregue em Moçambique</h2><p class="lead">Cada projecto é medido, desenhado e montado pela nossa equipa. Veja alguns dos trabalhos mais recentes.</p></div><a class="btn btn--line" href="projectos.html">Ver todos os projectos {IC["arrow"]}</a></div>
  <div class="grid g-3">{proj_home}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Em vídeo</span><h2>Obras reais, sem filtros</h2><p class="lead">Vídeos gravados nas nossas obras. Passe o rato ou toque para ver.</p></div><a class="btn btn--line" href="{IGL}" target="_blank" rel="noopener">{IC["ig"]} Mais no Instagram</a></div>
  <div class="reels">{''.join(REELS_NOVOS[:3])}</div>
</div></section>

<section class="section section--dark"><div class="wrap">
  <div class="vt">
    <div class="vframe reveal"><video src="assets/video/hero-mqs.mp4" poster="assets/img/cozinha-moderna.webp" muted playsinline preload="none"></video>
      <button class="vframe__btn" type="button" aria-label="Ver vídeo institucional"><span>{IC["play"]}</span></button></div>
    <div class="reveal">
      <span class="eyebrow">Conheça a MQS</span>
      <h2>Fábrica própria, soluções completas</h2>
      <p class="lead">Desde 2022 fabricamos cozinhas por medida, tectos falsos, lavandarias e mobiliário para quartos, e fornecemos electrodomésticos, transporte e logística a famílias, empresas e organizações.</p>
      <ul class="checks">
        <li>{IC["check"]} Produção e montagem por equipa própria</li>
        <li>{IC["check"]} Clientes particulares, empresas e organizações</li>
        <li>{IC["check"]} Showroom na Matola para ver materiais e acabamentos</li>
      </ul>
      <a class="btn btn--red" href="sobre.html">A nossa história {IC["arrow"]}</a>
      <p class="muted" style="margin-top:14px;font-size:.85rem"><span class="fill">[A PREENCHER: vídeo institucional — colar link do YouTube]</span></p>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Como funciona</span><h2>Do primeiro contacto à montagem</h2></div></div>
  {steps([('chat', 'Contacto', 'Fale connosco pelo formulário, WhatsApp ou visite o showroom.'), ('ruler', 'Visita e medição', 'Vamos ao local, medimos e ouvimos o que precisa.'), ('cube', 'Proposta e projecto 3D', 'Recebe um projecto visual e um orçamento claro.'), ('tool', 'Produção e montagem', 'Produzimos, entregamos e montamos no prazo combinado.')])}
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Destaques</span><h2>Promoções, eventos e acção social</h2></div><a class="btn btn--line" href="destaques.html">Ver todos {IC["arrow"]}</a></div>
  <div class="grid g-3">{HL_PROMO}{HL_SOCIAL}{HL_EVENT}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Confiança</span><h2>Quem já trabalha connosco</h2><p class="lead">Instituições governamentais, ONGs, empresas e famílias.</p></div></div>
  <div class="logos reveal">{''.join(f'<div class="logo-box"><img src="assets/img/cliente-{k}.webp" alt="{n}" loading="lazy"></div>' for k, n in CLIENTES)}</div>
</div></section>

<section class="section section--grey"><div class="wrap social-band">
  <div class="reveal">
    <span class="eyebrow">Siga-nos</span>
    <h2>Acompanhe as novidades nas redes</h2>
    <p class="lead">Obras novas, promoções e bastidores todas as semanas no Facebook e Instagram.</p>
    <div class="social-big">
      <a class="sb-fb" href="{FB}" target="_blank" rel="noopener">{IC["fb"]} Facebook</a>
      <a class="sb-ig" href="{IGL}" target="_blank" rel="noopener">{IC["ig"]} Instagram</a>
      <a class="sb-wa" href="#" data-wa-link>{IC["wa"]} WhatsApp</a>
    </div>
    <p class="muted" style="margin-top:14px;font-size:.85rem"><span class="fill">[A PREENCHER: @utilizador do Instagram e página do Facebook]</span></p>
  </div>
  <div class="insta reveal">{instagram()}</div>
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form()}</div></section>
''' + footer()
write('index.html', index)

# =============================================================== SOBRE
sobre = head('Sobre nós — MQS Matola Quick Service', 'Empresa moçambicana desde 2022: fábrica própria de mobiliário por medida, design de interiores, electrodomésticos e logística.', 'sobre', 'Olá MQS, gostaria de conhecer melhor a vossa empresa.') + header('sobre.html') + phero('loja-mqs', 'Sobre nós', 'Soluções à medida, com fábrica própria', 'Empresa moçambicana com operações desde 2022 — mobiliário por medida, interiores, electrodomésticos e logística.', ['<a href="index.html">Início</a>', '<span>Sobre</span>'], btn_quote('INT', 'Fale connosco')) + f'''
<section class="section"><div class="wrap split">
  <div class="reveal">
    <span class="eyebrow">Quem somos</span>
    <h2>Uma empresa moçambicana de soluções completas</h2>
    <p class="lead">A Matola Quick Service, Lda. iniciou as suas operações em 2022 e dedica-se ao mobiliário por medida, ao design de interiores, à comercialização de electrodomésticos e acessórios e aos serviços de transporte e logística.</p>
    <p>Contamos com fábrica própria, onde produzimos cozinhas por medida, tectos falsos, lavandarias, mobiliário para quartos e outras soluções para organizar, decorar e aproveitar melhor os espaços residenciais e comerciais.</p>
    <p>Complementamos a oferta com electrodomésticos, equipamentos e acessórios, e com transporte, recolha, entrega e distribuição de mercadorias, materiais e equipamentos — com responsabilidade, pontualidade e acompanhamento. Trabalhamos com particulares, empresas e organizações e estamos disponíveis para novas parcerias e projectos.</p>
  </div>
  <div class="split__img reveal"><img src="assets/img/obra-cozinha-preta.webp" alt="Cozinha por medida produzida pela MQS" loading="lazy">
    <div class="split__float"><b>2022</b><span>Início das operações · Matola</span></div></div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">A nossa história</span><h2>Linha do tempo</h2></div></div>
  <div class="timeline">
    <div class="tl reveal"><b>2022</b><div><h3>Início das operações</h3><p>Fábrica própria de mobiliário por medida e design de interiores na Matola.</p></div></div>
    <div class="tl reveal"><b>1500+</b><div><h3>Projectos entregues</h3><p>Cozinhas, tectos falsos, lavandarias, quartos, casas de banho e escritórios para particulares e empresas.</p></div></div>
    <div class="tl reveal"><b>Hoje</b><div><h3>Cinco áreas, um só parceiro</h3><p>Mobiliário & Interiores, Eletrodomésticos, Escritório & Institucional, Logística & Transporte e Peças Auto.</p></div></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Os nossos valores</span><h2>O que nos guia</h2><p class="lead"><span class="fill">[A PREENCHER: validar missão, visão e valores]</span></p></div></div>
  <div class="grid g-4">
    {svc('star', 'Qualidade', 'Materiais seleccionados e acabamento cuidado em cada peça.')}
    {svc('shield', 'Confiança', 'Relações profissionais duradouras, baseadas na qualidade e no compromisso.')}
    {svc('clock', 'Pontualidade', 'Prazos combinados são prazos cumpridos.')}
    {svc('hand', 'Responsabilidade', 'Acompanhamos cada projecto do início ao fim.')}
  </div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Equipa</span><h2>As pessoas por trás da MQS</h2></div></div>
  <div class="grid g-4">{''.join(f'<div class="svc reveal" style="text-align:center"><div class="svc__ic" style="margin:0 auto 14px;width:96px;height:96px;border-radius:50%">{IC["users"]}</div><h3>{r}</h3><p><span class="fill">[A PREENCHER: nome e foto]</span></p></div>' for r in ['Direcção Geral', 'Direcção Comercial', 'Produção & Montagem', 'Logística'])}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="showroom reveal">
    <div class="showroom__img"><img src="assets/img/loja-mqs.webp" alt="Showroom MQS" loading="lazy"></div>
    <div class="showroom__body"><span class="eyebrow">Showroom</span><h2>Venha conhecer-nos</h2>
      <p class="lead">Av./Rua 05 de Fevereiro, Bairro Matola G / C700, 2253 — Matola.</p>
      <div class="btn-row"><a class="btn btn--dark" href="contacto.html">Contactos e mapa {IC["arrow"]}</a><a class="btn btn--line" href="institucional.html#fornecedor">Documentação para fornecedores</a></div></div>
  </div>
</div></section>
''' + cta() + footer()
write('sobre.html', sobre)

# =============================================================== MOBILIÁRIO
def amb(n, img, title, text, items, thumbs, linha, price=None):
    li = ''.join(f'<li>{i}</li>' for i in items)
    th = ''.join(f'<img src="assets/img/{t}.webp" alt="" loading="lazy">' for t in thumbs) if thumbs else ''
    th = f'<div class="thumbs">{th}</div>' if th else ''
    p = f'<span class="price">A partir de <b><span class="fill">[A PREENCHER] MZN</span></b></span>' if price else ''
    return f'''<article class="amb reveal" id="{linha.lower().replace(' ', '-')}">
  <div class="amb__img"><img src="assets/img/{img}.webp" alt="{title}" loading="lazy"><span class="num">{n:02d}</span></div>
  <div class="amb__body"><h3>{title}</h3><p class="muted">{text}</p><ul>{li}</ul>{p}
    <div class="btn-row"><a class="btn btn--red btn--sm" href="contacto.html?servico=INT&amp;linha={linha}#orcamento">Pedir orçamento nesta linha</a></div>{th}</div>
</article>'''

mob = head('Mobiliário por Medida & Interiores — MQS', 'Cozinhas em L, em U, lineares e com ilha, roupeiros, closets, salas e painéis de TV por medida na Matola e Maputo.', 'mobiliario', 'Olá MQS, gostaria de um orçamento para mobiliário por medida.') + header('mobiliario.html') + phero('cozinha-moderna', 'Divisão 01 · Mobiliário & Interiores', 'Mobiliário por medida que transforma a sua casa', 'Cozinhas, roupeiros, salas e escritórios desenhados para o seu espaço — com projecto 3D, produção própria e montagem.', ['<a href="index.html">Início</a>', '<a href="index.html#solucoes">Soluções</a>', '<span>Mobiliário & Interiores</span>'], btn_quote('INT') + btn_wa(msg='Olá MQS, gostaria de um orçamento para mobiliário por medida.')) + f'''
{showroom_cozinha()}
<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Ambientes</span><h2>O que oferecemos</h2><p class="lead">Sala, quarto e cozinha com peças seleccionadas para o dia a dia — elegância atemporal, texturas refinadas e funcionalidade real.</p></div></div>
  {amb(1, 'obra-cozinha-preta', 'Cozinhas planeadas', 'A cozinha é o coração da casa. Desenhamos o layout ideal para o seu espaço e a sua forma de cozinhar.', ['Cozinha em L', 'Cozinha em U', 'Cozinha linear', 'Cozinha com ilha', 'Nichos e garrafeiras iluminadas', 'Eletrodomésticos de encastre'], ['obra-cozinha-preta-2', 'obra-cozinha-ilha', 'obra-cozinha-l-branca', 'obra-cozinha-lacada'], 'Cozinhas', True)}
  {amb(2, 'obra-sala-tv-larga', 'Sala & living', 'Painéis de TV, mobiliário, mesas de centro e soluções para living com iluminação integrada.', ['Painéis de TV', 'Móveis de TV', 'Mesas de centro', 'Aparadores e buffets'], ['obra-sala-tv', 'obra-movel-tv', 'obra-sala-tecto', 'obra-escritorio-quarto'], 'Sala', True)}
  {amb(3, 'obra-roupeiros-altos', 'Quartos, roupeiros e closets', 'Arrumação inteligente do chão ao tecto, com portas, gavetas e iluminação à medida.', ['Roupeiros e closets', 'Cabeceiras e toucadores', 'Quartos infantis', 'Escritório no quarto'], ['obra-roupeiro-lacado', 'obra-roupeiro-gavetas', 'obra-closet', 'obra-roupeiro'], 'Quartos', True)}
  {amb(4, 'recepcao-balcao', 'Hall, aparadores e escritório em casa', 'Primeiras impressões que contam e espaços de trabalho que inspiram.', ['Espelhos e consolas', 'Aparadores e buffets', 'Home office', 'Balcões e recepções'], None, 'Hall e escritorio')}
  {amb(5, 'obra-tecto-falso', 'Tectos falsos, casas de banho e lavandarias', 'Tectos falsos com iluminação embutida, móveis de casa de banho e lavandarias por medida, produzidos na nossa fábrica.', ['Tectos falsos', 'Iluminação LED embutida', 'Móveis de casa de banho', 'Lavandarias'], ['obra-wc', 'obra-wc-2', 'obra-tecto-falso-2', 'obra-loja-tecto'], 'Tectos e casas de banho', True)}
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Layouts de cozinha</span><h2>Qual é a cozinha certa para si?</h2></div></div>
  <div class="grid g-4">
    {svc('home', 'Cozinha em L', 'Ao abraçar duas paredes, elimina cantos perdidos e cria uma transição natural para a zona de refeições.')}
    {svc('cube', 'Cozinha em U', 'Três paredes dedicadas à eficiência: o triângulo perfeito entre frigorífico, pia e fogão.')}
    {svc('ruler', 'Cozinha linear', 'Bancada, fogão e arrumação numa só parede — máxima eficiência no menor espaço.')}
    {svc('users', 'Cozinha com ilha', 'Um bloco central multifuncional que transforma a cozinha no ponto de encontro da casa.')}
  </div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Detalhes e acabamentos</span><h2>A qualidade está nos detalhes</h2><p class="lead">Puxadores, gavetas, organizadores, dobradiças e materiais seleccionados.</p></div></div>
  <div class="grid g-4">
    {prod('paineis-cores', 'Painéis MDF', 'Dezenas de cores e texturas, madeira, lacados e brilho.', 'INT', 'Paineis')}
    {prod('orla', 'Orlas', 'Acabamento de bordas resistente e a combinar.', 'INT', 'Orlas')}
    {prod('dobradica', 'Ferragens', 'Dobradiças com amortecimento e compassos.', 'INT', 'Ferragens')}
    {prod('gaveta-talheres', 'Organizadores', 'Gavetas e acessórios internos por medida.', 'INT', 'Organizadores')}
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Obras reais</span><h2>Veja o nosso trabalho em vídeo</h2></div><a class="btn btn--line" href="projectos.html">Ver portfólio {IC["arrow"]}</a></div>
  <div class="reels">{''.join(REELS_NOVOS)}</div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Processo</span><h2>Como trabalhamos</h2></div></div>
  {steps([('chat', 'Contacto', 'Conte-nos a sua ideia por formulário, WhatsApp ou no showroom.'), ('ruler', 'Medição', 'Visita técnica para medir e avaliar o espaço.'), ('cube', 'Projecto 3D', 'Proposta visual e orçamento detalhado.'), ('tool', 'Montagem', 'Produção, entrega e montagem pela nossa equipa.')])}
</div></section>

<section class="section"><div class="wrap" style="max-width:860px">
  <div class="head"><div><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas comuns</h2></div></div>
  {faq([('Quanto tempo demora uma cozinha por medida?', 'Depende do tamanho e dos materiais. Em média <span class="fill">[A PREENCHER: X a Y semanas]</span> desde a aprovação do projecto.'), ('A visita técnica tem custo?', '<span class="fill">[A PREENCHER: gratuita na Matola/Maputo? custo noutras províncias?]</span>'), ('Fazem projecto 3D antes de produzir?', 'Sim. Recebe um projecto visual para aprovar antes de iniciarmos a produção.'), ('Que garantia oferecem?', '<span class="fill">[A PREENCHER: período de garantia]</span>'), ('Trabalham fora da Matola e Maputo?', '<span class="fill">[A PREENCHER: províncias atendidas]</span>')])}
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form('INT')}</div></section>
''' + footer()
write('mobiliario.html', mob)

# =============================================================== ELETRODOMÉSTICOS
ele = head('Eletrodomésticos & Equipamentos — MQS', 'Fornos, placas, frigoríficos, máquinas de lavar, micro-ondas, TV e som para casas, empresas e projectos.', 'eletrodomesticos', 'Olá MQS, gostaria de informações sobre eletrodomésticos.') + header('eletrodomesticos.html') + phero('eletro-grupo', 'Divisão 02 · Eletrodomésticos', 'Eletrodomésticos para casa, empresa e projecto', 'Electrodomésticos, equipamentos e acessórios com preço competitivo e qualidade consistente — de uma unidade a grandes volumes.', ['<a href="index.html">Início</a>', '<a href="index.html#solucoes">Soluções</a>', '<span>Eletrodomésticos</span>'], btn_quote('ELE') + btn_wa(msg='Olá MQS, gostaria de informações sobre eletrodomésticos.')) + f'''
<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Categorias</span><h2>O que fornecemos</h2><p class="lead">Consulte disponibilidade e preço — enviamos proposta para particulares e empresas.</p></div></div>
  <div class="grid g-4">
    {prod('forno', 'Fornos', 'Fornos de encastre eléctricos e multifunções.', 'ELE', 'Fornos')}
    {prod('placa-inducao', 'Placas', 'Placas a gás, vitrocerâmicas e de indução.', 'ELE', 'Placas')}
    {prod('fogao', 'Fogões', 'Fogões de 4 a 6 bocas com forno.', 'ELE', 'Fogoes')}
    {prod('micro-ondas', 'Micro-ondas', 'De bancada e de encastre.', 'ELE', 'Micro-ondas')}
    {prod('frigorifico', 'Frio', 'Frigoríficos, side-by-side e arcas.', 'ELE', 'Frigorificos')}
    {prod('maquina-lavar', 'Lavandaria', 'Máquinas de lavar e secar roupa.', 'ELE', 'Maquinas de lavar')}
    {prod('maquina-loica', 'Máq. loiça', 'Máquinas de lavar loiça de várias capacidades.', 'ELE', 'Maquinas de loica')}
    {prod('lava-loica', 'Lava-loiças', 'Lava-loiças em inox e torneiras.', 'ELE', 'Lava-loicas')}
    {prod('televisor', 'Televisores', 'Smart TV de várias polegadas.', 'ELE', 'TV')}
    {prod('som', 'Som', 'Barras de som, home cinema e colunas.', 'ELE', 'Som')}
    {prod('colunas-som', 'Som profissional', 'Colunas activas e equipamento para eventos.', 'ELE', 'Som profissional')}
    {prod('gerador', 'Energia', 'Geradores e equipamento de apoio.', 'ELE', 'Geradores')}
  </div>
  <p class="muted" style="margin-top:20px"><span class="fill">[A PREENCHER: confirmar categorias e marcas representadas]</span></p>
</div></section>

<section class="section section--grey"><div class="wrap split">
  <div class="split__img reveal"><img src="assets/img/obra-cozinha-preta.webp" alt="Cozinha com eletrodomésticos de encastre" loading="lazy"><div class="split__float"><b>1+1</b><span>Cozinha e eletrodomésticos num só orçamento</span></div></div>
  <div class="reveal">
    <span class="eyebrow">Para cozinhas por medida</span>
    <h2>Encastre perfeito, à primeira</h2>
    <p class="lead">Quando desenhamos a sua cozinha, os eletrodomésticos entram no projecto desde o início — medidas certas, ventilação e acabamento.</p>
    <ul class="checks"><li>{IC["check"]} Fornos, micro-ondas e placas de encastre</li><li>{IC["check"]} Colunas de encastre para frigorífico</li><li>{IC["check"]} Montagem e ligação pela nossa equipa</li></ul>
    <a class="btn btn--red" href="mobiliario.html">Ver cozinhas por medida {IC["arrow"]}</a>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Marcas</span><h2>Trabalhamos com marcas de confiança</h2></div></div>
  <div class="logos logos--7 reveal">{''.join(f'<div class="logo-box"><img src="assets/img/marca-{k}.webp" alt="{n}" loading="lazy"></div>' for k, n in MARCAS)}</div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="grid g-3">
    {svc('building', 'Para empresas e projectos', 'Volumes, faturação e entregas programadas para escritórios, hotéis, residências e projectos.')}
    {svc('truck', 'Entrega e instalação', 'Entregamos e instalamos com a nossa própria frota.')}
    {svc('shield', 'Garantia', 'Produtos com garantia. <span class="fill">[A PREENCHER: condições]</span>')}
  </div>
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form('ELE')}</div></section>
''' + footer()
write('eletrodomesticos.html', ele)

# =============================================================== INSTITUCIONAL
inst = head('Escritório & Institucional — MQS', 'Mobiliário de escritório, salas de reunião, material de escritório, EPI e fornecimento a Governo, ONGs e projectos.', 'institucional', 'Olá MQS, represento uma organização e gostaria de uma proposta.') + header('institucional.html') + phero('escritorio-open', 'Divisão 03 · Escritório & Institucional', 'Equipamos empresas, instituições e projectos', 'Mobiliário de escritório, salas de reunião, material de escritório, EPI e fardamento — com a experiência de quem fornece Governo, ONGs e mega-projectos.', ['<a href="index.html">Início</a>', '<a href="index.html#solucoes">Soluções</a>', '<span>Escritório & Institucional</span>'], btn_quote('ESC', 'Pedir proposta') + '<a class="btn btn--ghost" href="#fornecedor">Registo de fornecedor</a>') + f'''
<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Mobiliário de escritório</span><h2>Espaços de trabalho que funcionam</h2><p class="lead">Do posto individual à sala de reuniões e recepção — standard ou por medida.</p></div></div>
  <div class="grid g-4">
    {prod('postos-trabalho', 'Postos de trabalho', 'Bancadas operativas e open-space.', 'ESC', 'Postos de trabalho')}
    {prod('mesa-reuniao', 'Salas de reunião', 'Mesas de reunião e conferência.', 'ESC', 'Mesas de reuniao')}
    {prod('balcao-recepcao', 'Recepção', 'Balcões de recepção por medida.', 'ESC', 'Recepcao')}
    {prod('cadeira-direccao', 'Cadeiras', 'Direcção, operativas e de visita.', 'ESC', 'Cadeiras')}
    {prod('armario', 'Arquivo', 'Armários, estantes e arquivo.', 'ESC', 'Arquivo')}
    {prod('fotocopiadora', 'Equipamento', 'Impressoras, fotocopiadoras e IT.', 'ESC', 'Equipamento')}
    {prod('pastas', 'Material', 'Material de escritório e consumíveis.', 'ESC', 'Material de escritorio')}
    {prod('fardamento-refl', 'Fardamento & EPI', 'Fardamento, calçado e protecção individual.', 'ESC', 'EPI')}
  </div>
</div></section>

<section class="section section--grey"><div class="wrap split">
  <div class="reveal">
    <span class="eyebrow">Fornecimento institucional</span>
    <h2>Parceiro de Governo, ONGs e mega-projectos</h2>
    <p class="lead">Respondemos a cotações e concursos com documentação completa, prazos cumpridos e entrega com a nossa logística.</p>
    <ul class="checks">
      <li>{IC["check"]} Mobiliário escolar, hospitalar e de escritório em volume</li>
      <li>{IC["check"]} EPI, fardamento e equipamento de construção</li>
      <li>{IC["check"]} Materiais industriais e tecnologia via parceiros sul-africanos</li>
      <li>{IC["check"]} Transporte e distribuição para vários pontos</li>
    </ul>
    <div class="btn-row">{btn_quote('ESC', 'Pedir cotação')}<a class="btn btn--line" href="logistica.html">Logística {IC["arrow"]}</a></div>
  </div>
  <div class="split__img reveal"><img src="assets/img/sala-aula.webp" alt="Salas de aula equipadas pela MQS" loading="lazy"><div class="split__float"><b>Obra</b><span>Mobiliário escolar entregue e montado pela MQS</span></div></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Equipamento & protecção</span><h2>EPI, fardamento e construção</h2></div></div>
  <div class="grid g-4">
    {prod('epi-bombeiro', 'Protecção', 'Equipamento de protecção individual.', 'ESC', 'EPI')}
    {prod('botas', 'Calçado', 'Botas de segurança e calçado técnico.', 'ESC', 'Calcado')}
    {prod('fardamento-refl', 'Fardamento', 'Fardas com refletor e personalização.', 'ESC', 'Fardamento')}
    {prod('betoneira', 'Construção', 'Equipamentos e ferramentas de obra.', 'ESC', 'Construcao')}
  </div>
</div></section>

<section class="section section--grey" id="fornecedor"><div class="wrap split">
  <div class="split__img reveal"><img src="assets/img/epi-capacete.webp" alt="" loading="lazy" style="aspect-ratio:4/4.4"></div>
  <div class="reveal">
    <span class="eyebrow">Cadastro de fornecedores</span>
    <h2>Inclua a MQS na sua base de fornecedores</h2>
    <p class="lead">Gostaríamos de integrar a base de dados de fornecedores da sua organização e participar em futuras cotações, concursos ou processos de contratação.</p>
    <ul class="docs-list">
      <li>{IC["doc"]} Alvará e certidões — enviados mediante pedido</li>
      <li>{IC["doc"]} NUIT e documentação legal</li>
      <li>{IC["doc"]} Perfil da empresa e capacidade operacional</li>
      <li>{IC["users"]} Reunião de apresentação</li>
    </ul>
    <div class="btn-row"><a class="btn btn--red" href="contacto.html?servico=FOR#orcamento">Pedir apresentação {IC["arrow"]}</a><a class="btn btn--line" href="#">{IC["download"]} Perfil da empresa (PDF)</a></div>
    <p class="muted" style="margin-top:12px;font-size:.85rem"><span class="fill">[A PREENCHER: PDF do perfil da empresa]</span></p>
  </div>
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form('ESC')}</div></section>
''' + footer()
write('institucional.html', inst)

# =============================================================== LOGÍSTICA
logi = head('Logística & Transporte — MQS', 'Transporte e entrega de mercadorias, recolha e distribuição de materiais, apoio logístico a projectos e eventos em Moçambique.', 'logistica', 'Olá MQS, preciso de uma cotação de transporte.') + header('logistica.html') + phero('camiao-estrada', 'Divisão 04 · Logística & Transporte', 'Logística, transporte e distribuição com pontualidade e segurança', 'Para empresas, organizações e projectos — entregas pontuais ou mediante contrato, de ponta a ponta do país.', ['<a href="index.html">Início</a>', '<a href="index.html#solucoes">Soluções</a>', '<span>Logística & Transporte</span>'], btn_quote('LOG', 'Pedir cotação de transporte') + '<a class="btn btn--ghost" href="institucional.html#fornecedor">Registar como fornecedor</a>') + f'''
<section class="stats"><div class="wrap"><div class="stats__grid reveal">
  <div class="stat stat--dark"><b>24<i>h</i></b><span>resposta a pedidos de cotação</span></div>
  <div class="stat"><b><span class="fill">[00]</span></b><span>viaturas na frota <span class="fill">[A PREENCHER]</span></span></div>
  <div class="stat"><b><span class="fill">[00]</span><i>%</i></b><span>entregas no prazo <span class="fill">[A PREENCHER]</span></span></div>
  <div class="stat"><b><span class="fill">[00]</span></b><span>províncias servidas <span class="fill">[A PREENCHER]</span></span></div>
</div></div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Os nossos serviços</span><h2>Tudo o que a sua carga precisa</h2><p class="lead">Trabalhamos de acordo com os procedimentos de cada cliente.</p></div>{btn_quote('LOG', 'Pedir cotação')}</div>
  <div class="grid g-4">
    {svc('truck', 'Transporte e entrega de mercadorias', 'Entregas seguras e dentro do prazo.')}
    {svc('box', 'Recolha e distribuição de materiais', 'Recolhemos e distribuímos por vários pontos.')}
    {svc('gear', 'Transporte de equipamentos e bens', 'Cargas pesadas, delicadas ou volumosas.')}
    {svc('warehouse', 'Entregas entre armazéns e locais de projecto', 'Armazéns, escritórios, lojas e obras.')}
    {svc('route', 'Apoio logístico a projectos e campo', 'Operações em actividades de campo.')}
    {svc('store', 'Transporte associado a fornecimento', 'Compramos, transportamos e entregamos.')}
    {svc('cal', 'Apoio a eventos e actividades institucionais', 'Montagem e transporte para eventos.')}
    {svc('flex', 'Serviço pontual ou por contrato', 'Flexível ao volume e frequência.')}
  </div>
</div></section>

<section class="section section--dark"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Compromisso com o cliente</span><h2>Cinco garantias em cada operação</h2></div></div>
  <div class="commit reveal">
    <div>{IC["clock"]}<b>Pontualidade</b><span>Cumprimento rigoroso dos prazos.</span></div>
    <div>{IC["shield"]}<b>Segurança</b><span>Movimentação cuidada das mercadorias.</span></div>
    <div>{IC["chat"]}<b>Comunicação</b><span>Contacto regular durante a operação.</span></div>
    <div>{IC["flex"]}<b>Flexibilidade</b><span>Operação ajustada às suas necessidades.</span></div>
    <div>{IC["hand"]}<b>Responsabilidade</b><span>Acompanhamento do início ao fim.</span></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Processo</span><h2>Da recolha ao comprovativo de entrega</h2></div></div>
  {steps([('doc', 'Pedido de cotação', 'Indique origem, destino, carga e prazo.'), ('box', 'Recolha', 'Recolhemos no local combinado, com guia de entrega.'), ('truck', 'Transporte', 'Acompanhamento e comunicação durante o trajecto.'), ('check', 'Entrega e comprovativo', 'Entrega confirmada com comprovativo assinado.')])}
</div></section>

<section class="section section--grey"><div class="wrap split">
  <div class="split__img reveal"><img src="assets/img/carga-caixas.webp" alt="Carga e descarga de mercadorias" loading="lazy"></div>
  <div class="reveal">
    <span class="eyebrow">Apoio a organizações e projectos</span>
    <h2>Trabalhamos com os seus procedimentos</h2>
    <p class="lead">Estamos disponíveis para apoiar projectos que envolvam distribuição de materiais, transporte de equipamentos e entregas em diferentes localidades.</p>
    <ul class="docs-list">
      <li>{IC["doc"]} Guias de entrega</li>
      <li>{IC["check"]} Comprovativos de entrega</li>
      <li>{IC["route"]} Registos de transporte</li>
      <li>{IC["doc"]} Outros documentos operacionais solicitados</li>
    </ul>
    <div class="btn-row"><a class="btn btn--red" href="contacto.html?servico=FOR#orcamento">Pedir reunião de apresentação</a><a class="btn btn--line" href="institucional.html#fornecedor">Cadastro de fornecedores</a></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Frota</span><h2>Viaturas para cada tipo de carga</h2><p class="lead"><span class="fill">[A PREENCHER: tipos de viatura, capacidade em toneladas, GPS, seguro de carga — substituir por fotos da frota MQS]</span></p></div></div>
  <div class="grid g-3">
    {''.join(f'<div class="proj-card reveal"><div class="proj"><img src="assets/img/{i}.webp" alt="" loading="lazy" style="aspect-ratio:4/3.2"></div><div class="proj__meta"><small>{c}</small><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in [('camioes-brancos', 'Ligeiros', 'Furgões e camiões leves', 'Distribuição urbana e entregas rápidas.'), ('camiao-vermelho', 'Médios / pesados', 'Camiões de carga', 'Mercadorias, equipamentos e materiais.'), ('contentor-grua', 'Contentores', 'Transporte de contentores', 'Do porto ao armazém ou ao projecto.')])}
  </div>
</div></section>

<section class="section section--grey"><div class="wrap" style="max-width:860px">
  <div class="head"><div><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre transporte</h2></div></div>
  {faq([('Fazem transporte para todo o país?', '<span class="fill">[A PREENCHER: rotas e províncias cobertas]</span>'), ('A carga tem seguro?', '<span class="fill">[A PREENCHER]</span>'), ('Trabalham por contrato?', 'Sim. Fazemos serviços pontuais ou mediante contrato, com condições ajustadas ao volume e frequência.'), ('Emitem guias e comprovativos de entrega?', 'Sim. Trabalhamos com guias de entrega, comprovativos e registos de transporte conforme os procedimentos do cliente.')])}
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form('LOG', title='Peça a sua cotação de transporte', text='Indique origem, destino e tipo de carga. Respondemos em até 24 horas úteis com a melhor solução.')}</div></section>
''' + footer()
write('logistica.html', logi)

# =============================================================== PEÇAS
pec = head('Peças & Acessórios Auto — MQS', 'Peças auto na Matola: suspensão, amortecedores, rótulas, travões, filtros, correias, baterias e acessórios.', 'pecas', 'Olá MQS, procuro uma peça para a minha viatura (marca/modelo/ano): ') + header('pecas.html') + f'''
<section class="phero phero--red">
  <div class="phero__media"><img src="assets/img/pecas-banner.webp" alt="" style="object-position:right center"></div>
  <div class="wrap"><div class="phero__inner">
    <nav class="crumbs" aria-label="Caminho"><a href="index.html">Início</a> <span aria-hidden="true">/</span> <a href="index.html#solucoes">Soluções</a> <span aria-hidden="true">/</span> <span>Peças Auto</span></nav>
    <span class="eyebrow" style="color:#fff">Divisão 05 · Peças & Acessórios Auto</span>
    <h1>Temos à sua disposição diversas peças</h1>
    <p>Diga-nos a marca, o modelo e o ano da sua viatura — encontramos a peça certa e respondemos rapidamente.</p>
    <div class="btn-row"><a class="btn btn--white" href="contacto.html?servico=PEC#orcamento">Pedir peça {IC["arrow"]}</a>{btn_wa('Pedir por WhatsApp', msg='Olá MQS, procuro uma peça para a minha viatura (marca/modelo/ano): ')}</div>
  </div></div>
</section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Categorias</span><h2>Guia de peças</h2><p class="lead">Escolha a categoria e peça a sua cotação. <span class="fill">[A PREENCHER: confirmar categorias e trocar por fotos próprias]</span></p></div></div>
  <div class="grid g-4">
    {prod('peca-suspensao', 'Amortecedores', 'Dianteiros e traseiros para ligeiros e 4x4.', 'PEC', 'Amortecedores')}
    {prod('peca-kit', 'Kits de suspensão', 'Amortecedores, molas e kits completos.', 'PEC', 'Kits de suspensao')}
    {prod('peca-rotula', 'Rótulas & direcção', 'Rótulas, terminais e braços.', 'PEC', 'Rotulas')}
    {prod('peca-amortecedor', 'Barras & tirantes', 'Barras estabilizadoras, tirantes e casquilhos.', 'PEC', 'Barras e tirantes')}
  </div>
  <div class="grid g-4" style="margin-top:28px">
    {svc('gear', 'Travões', 'Discos, pastilhas, calços e maxilas.')}
    {svc('search', 'Filtros', 'Óleo, ar, combustível e habitáculo.')}
    {svc('route', 'Correias & rolamentos', 'Correias de distribuição e acessórios.')}
    {svc('bolt', 'Baterias & iluminação', 'Baterias, faróis e lâmpadas.')}
  </div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="grid g-3">
    {svc('shield', 'Qualidade verificada', 'Peças seleccionadas de fornecedores de confiança.')}
    {svc('tag', 'Bom preço', 'Preço competitivo e peças de confiança.')}
    {svc('truck', 'Entrega rápida', 'Entrega na Matola e Maputo. <span class="fill">[A PREENCHER: prazos]</span>')}
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Como pedir</span><h2>Encontre a peça certa em 3 passos</h2></div></div>
  <div class="steps" style="grid-template-columns:repeat(3,1fr)">
    <div class="step reveal"><div class="step__dot">{IC["doc"]}</div><small>PASSO 01</small><h3>Dados da viatura</h3><p>Marca, modelo, ano e, se possível, o nº de chassis.</p></div>
    <div class="step reveal"><div class="step__dot">{IC["search"]}</div><small>PASSO 02</small><h3>Foto ou referência</h3><p>Envie uma foto da peça antiga ou a referência.</p></div>
    <div class="step reveal"><div class="step__dot">{IC["check"]}</div><small>PASSO 03</small><h3>Cotação e entrega</h3><p>Confirmamos disponibilidade, preço e entrega.</p></div>
  </div>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Marcas atendidas</span><h2>Para as viaturas mais comuns em Moçambique</h2></div></div>
  <div class="brands reveal">{''.join(f'<span>{b}</span>' for b in ['Toyota', 'Nissan', 'Mitsubishi', 'Isuzu', 'Ford', 'Mazda', 'Honda', 'Hyundai'])}<span class="fill">[A PREENCHER: confirmar marcas]</span></div>
</div></section>

<section class="section section--tight"><div class="wrap">{quote_form('PEC', title='Peça a sua peça', text='Indique os dados da viatura e a peça que procura. Respondemos com disponibilidade e preço.')}</div></section>
''' + footer()
write('pecas.html', pec)

# =============================================================== PROJECTOS
projects = [
 ('cozinha-showroom', 'INT', 'Showroom · Cozinha', 'Cozinha em exposição no showroom', 'Showroom MQS, Matola'),
 ('cozinha-moderna', 'INT', 'Cozinha · Mobiliário', 'Cozinha moderna em cinza e branco', 'Matola'),
 ('cozinha-madeira', 'INT', 'Cozinha · Mobiliário', 'Cozinha em madeira com bancada clara', 'Matola'),
 ('obra-cozinha-preta', 'INT', 'Cozinha · Mobiliário', 'Cozinha lacada preta com bancada em pedra', 'Matola'),
 ('obra-cozinha-ilha', 'INT', 'Cozinha · Mobiliário', 'Cozinha com ilha em mármore', 'Maputo'),
 ('obra-sala-tv-larga', 'INT', 'Sala', 'Parede de TV e móvel suspenso', 'Residência'),
 ('obra-tecto-falso', 'INT', 'Tecto falso', 'Tecto falso com iluminação LED', 'Loja'),
 ('obra-wc', 'INT', 'Casa de banho', 'Móvel de casa de banho suspenso', 'Residência'),
 ('sala-aula', 'ESC', 'Institucional', 'Mobiliário para salas de aula', 'Instituição de ensino'),
 ('recepcao-balcao', 'ESC', 'Escritório', 'Balcão de recepção por medida', 'Empresa'),
 ('gabinete', 'ESC', 'Escritório', 'Gabinete de direcção', 'Empresa'),
 ('obra-roupeiros-altos', 'INT', 'Quarto · Roupeiro', 'Roupeiros por medida até ao tecto', 'Residência'),
 ('obra-closet', 'INT', 'Quarto · Closet', 'Closet por medida', 'Residência'),
 ('camiao-vermelho', 'LOG', 'Logística', 'Distribuição de materiais para projecto', 'Várias províncias'),
 ('obra-estante', 'ESC', 'Escritório', 'Estantes em madeira', 'Empresa'),
]
pcards = ''.join(f'<a class="proj-card reveal" data-cat="{c}" href="contacto.html?servico={c}&amp;linha={t}#orcamento"><div class="proj"><img src="assets/img/{i}.webp" alt="{t}" loading="lazy"><span class="badge-real">Obra MQS</span></div><div class="proj__meta"><small>{k}</small><h3>{t}</h3><p>{p} · <span class="fill">[A PREENCHER: ano / cliente]</span></p></div></a>' for i, c, k, t, p in projects)
proj = head('Projectos — Portfólio MQS', 'Portfólio de cozinhas, roupeiros, escritórios, mobiliário institucional e logística entregues pela MQS em Moçambique.', 'projectos', 'Olá MQS, vi o vosso portfólio e quero um projecto assim.') + header('projectos.html') + phero('cozinha-madeira', 'Portfólio', 'Projectos entregues', 'Cada projecto conta uma história de confiança. Veja o que já fizemos — e imagine o que podemos fazer por si.', ['<a href="index.html">Início</a>', '<span>Projectos</span>'], btn_quote('INT', 'Quero um projecto assim')) + f'''
<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Em vídeo</span><h2>Obras reais</h2></div></div>
  <div class="reels">{''.join(REELS_NOVOS) + REELS}</div>
</div></section>
<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Galeria</span><h2>Todos os projectos</h2></div></div>
  <div class="filters" data-filter-group="#proj-grid" role="group" aria-label="Filtrar projectos">
    <button type="button" data-filter="all" aria-pressed="true">Todos</button>
    <button type="button" data-filter="INT" aria-pressed="false">Mobiliário & Interiores</button>
    <button type="button" data-filter="ESC" aria-pressed="false">Escritório & Institucional</button>
    <button type="button" data-filter="LOG" aria-pressed="false">Logística</button>
  </div>
  <div class="grid g-3" id="proj-grid">{pcards}</div>
  <p class="muted" style="margin-top:20px;font-size:.88rem"><span class="fill">[A PREENCHER: substituir por fotografias profissionais de cada obra, com local, ano e cliente]</span></p>
</div></section>
''' + cta('Quer um projecto como estes?', 'Conte-nos a sua ideia — fazemos a medição, o projecto 3D e a montagem.') + footer()
write('projectos.html', proj)

# =============================================================== DESTAQUES
dest = head('Destaques — Promoções, Eventos e Acção Social | MQS', 'Promoções, eventos, acções sociais e novidades da Matola Quick Service.', 'destaques', 'Olá MQS, vi um destaque no vosso site e gostaria de saber mais.') + header('destaques.html') + phero('loja-mqs', 'Destaques', 'Promoções, eventos e acção social', 'Acompanhe as campanhas em curso, os nossos eventos e o trabalho que fazemos pela comunidade.', ['<a href="index.html">Início</a>', '<span>Destaques</span>'], '<a class="btn btn--red" href="#promo-cozinhas">Promoção em curso ' + IC['arrow'] + '</a>' + btn_wa(msg='Olá MQS, quero saber mais sobre a promoção em curso.')) + f'''
<section class="section"><div class="wrap">
  <article class="hl hl--feature reveal" id="promo-cozinhas" data-until="2026-12-31">
    <div class="hl__img"><img src="assets/img/cozinha-showroom.webp" alt="Cozinha em exposição no showroom MQS"><span class="hl__type">Promoção em curso</span></div>
    <div class="hl__body">
      <span class="hl__date">{IC["cal"]} Válida até 31 de Dezembro de 2026</span>
      <h3>Campanha de Fim de Ano: a cozinha dos seus sonhos</h3>
      <p>Projecto 3D sem custo e condições especiais para cozinhas por medida encomendadas até ao fim do ano. <span class="fill">[A PREENCHER: condições reais da campanha]</span></p>
      <div class="countdown" data-countdown="2026-12-31"></div>
      <div class="btn-row" style="margin-top:10px"><a class="btn btn--red" href="contacto.html?servico=INT&amp;linha=Promocao%20Fim%20de%20Ano#orcamento">Aproveitar promoção {IC["arrow"]}</a>{btn_wa('Partilhar', msg='Vejam esta promoção da MQS: cozinhas por medida com condições especiais até 31/12!', cls='btn--line')}</div>
    </div>
  </article>
</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Todos os destaques</span><h2>Novidades da MQS</h2></div></div>
  <div class="filters" data-filter-group="#hl-grid" role="group" aria-label="Filtrar destaques">
    <button type="button" data-filter="all" aria-pressed="true">Todos</button>
    <button type="button" data-filter="promocao" aria-pressed="false">Promoções</button>
    <button type="button" data-filter="evento" aria-pressed="false">Eventos</button>
    <button type="button" data-filter="social" aria-pressed="false">Acção social</button>
    <button type="button" data-filter="novidade" aria-pressed="false">Novidades</button>
  </div>
  <div class="grid g-3" id="hl-grid">{HL_PROMO}{HL_SOCIAL}{HL_EVENT}{HL_NEWS}
    {hl('escritorio-open', 'Promoção', 'promocao', '<span class="fill">[A PREENCHER: validade]</span>', 'Pacote escritório completo', 'Postos de trabalho, cadeiras e arquivo para equipar o seu escritório. <span class="fill">[A PREENCHER: condições]</span>', 'institucional.html')}
    {hl('carga-caixas', 'Acção social', 'social', '<span class="fill">[A PREENCHER: data]</span>', 'Apoio logístico a campanha solidária', 'Transporte gratuito de donativos para comunidades. <span class="fill">[A PREENCHER: detalhes]</span>')}
  </div>
  <p class="muted" style="margin-top:20px;font-size:.88rem"><span class="fill">[A PREENCHER: os destaques acima são exemplos — substituir por campanhas, eventos e acções reais]</span></p>
</div></section>

<section class="section"><div class="wrap social-band">
  <div class="reveal"><span class="eyebrow">Não perca nada</span><h2>Siga a MQS nas redes sociais</h2><p class="lead">As promoções saem primeiro no Facebook, Instagram e WhatsApp.</p>
    <div class="social-big"><a class="sb-fb" href="{FB}" target="_blank" rel="noopener">{IC["fb"]} Facebook</a><a class="sb-ig" href="{IGL}" target="_blank" rel="noopener">{IC["ig"]} Instagram</a><a class="sb-wa" href="#" data-wa-link>{IC["wa"]} WhatsApp</a></div></div>
  <div class="insta reveal">{instagram()}</div>
</div></section>
''' + footer()
write('destaques.html', dest)

# =============================================================== CONTACTO
cont = head('Contacto e Orçamento — MQS', 'Peça o seu orçamento à Matola Quick Service. Telefone e WhatsApp +258 84 311 3110, comercial +258 87 041 1411, email mqs@matolaquickservice.co.mz.', 'contacto', 'Olá MQS, gostaria de falar com a vossa equipa.') + header('contacto.html') + phero('recepcao-balcao', 'Contacto', 'Fale connosco', 'Peça o seu orçamento, visite o showroom ou fale connosco pelo WhatsApp — respondemos em até 24 horas úteis.', ['<a href="index.html">Início</a>', '<span>Contacto</span>'], '<a class="btn btn--red" href="#orcamento">Pedir orçamento ' + IC['arrow'] + '</a>' + btn_wa()) + f'''
<section class="stats"><div class="wrap"><div class="stats__grid reveal">
  <a class="stat" href="tel:+258843113110"><b style="font-size:1.3rem">{IC["phone"].replace('<svg', '<svg style="width:28px;color:var(--red);margin-bottom:10px"')}+258 84 311 3110</b><span>Telefone</span></a>
  <a class="stat" href="#" data-wa-link><b style="font-size:1.3rem">{IC["wa"].replace('<svg', '<svg style="width:28px;color:#25D366;margin-bottom:10px"')}+258 84 311 3110</b><span>WhatsApp</span></a>
  <a class="stat" href="mailto:mqs@matolaquickservice.co.mz"><b style="font-size:1.05rem;word-break:break-all">{IC["mail"].replace('<svg', '<svg style="width:28px;color:var(--red);margin-bottom:10px"')}mqs@matolaquickservice.co.mz</b><span>Email</span></a>
  <div class="stat stat--dark"><b style="font-size:1.05rem">{IC["pin"].replace('<svg', '<svg style="width:28px;color:#FF6B6F;margin-bottom:10px"')}Bairro Matola G / C700</b><span>Av./Rua 05 de Fevereiro, 2253</span></div>
</div></div></section>

<section class="section"><div class="wrap">{quote_form('INT')}</div></section>

<section class="section section--grey"><div class="wrap">
  <div class="grid g-2" style="align-items:center">
    <div class="reveal"><span class="eyebrow">Onde estamos</span><h2>Showroom MQS na Matola</h2>
      <ul class="info-list">
        <li><span class="ic">{IC["pin"]}</span><div><small>Morada</small><b>Av./Rua 05 de Fevereiro, Bairro Matola G / C700, 2253</b><br><span class="fill">[A PREENCHER: confirmar pin no Google Maps]</span></div></li>
        <li><span class="ic">{IC["clock"]}</span><div><small>Horário</small><b>Segunda a Sexta 8h–17h · Sábado 8h–12h</b></div></li>
        <li><span class="ic">{IC["phone"]}</span><div><small>Contacto comercial</small><b><a href="tel:+258870411411">+258 87 041 1411</a> · Eulália Arlete</b></div></li>
      </ul>
      <a class="btn btn--dark" href="https://www.google.com/maps/search/?api=1&amp;query=Matola+Quick+Service+Matola" target="_blank" rel="noopener">{IC["pin"]} Abrir no Google Maps</a></div>
    <div class="map reveal"><iframe title="Mapa — Matola" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Matola+G,+Matola,+Mo%C3%A7ambique&amp;output=embed"></iframe></div>
  </div>
</div></section>

<section class="section" id="catalogo"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Catálogos</span><h2>Descarregue os nossos catálogos</h2><p class="lead">Veja a nossa oferta com calma e envie-nos as referências que lhe interessam.</p></div></div>
  <div class="grid g-3">
    {''.join(f'<div class="cat reveal"><img src="assets/img/{i}.webp" alt="" loading="lazy"><div><h3>{t}</h3><p>{d}</p><a class="btn btn--red btn--sm" href="#">{IC["download"]} Descarregar</a></div></div>' for i, t, d in [('cozinha-moderna', 'Mobiliário & Interiores', 'Cozinhas, salas, quartos e acabamentos. PDF'), ('pecas-card', 'Peças Auto', 'Categorias e marcas atendidas. PDF'), ('loja-mqs', 'Perfil da Empresa', 'Para procurement e fornecedores. PDF')])}
  </div>
  <p class="muted" style="margin-top:16px;font-size:.88rem"><span class="fill">[A PREENCHER: ficheiros PDF finais dos catálogos]</span></p>
</div></section>
''' + footer()
write('contacto.html', cont)

# =============================================================== PRIVACIDADE
priv = head('Política de Privacidade — MQS', 'Política de privacidade, cookies e termos de uso do site da Matola Quick Service.', 'privacidade', 'Olá MQS, tenho uma questão sobre os meus dados.') + header('privacidade.html') + phero('escritorio-open', 'Legal', 'Política de privacidade', 'Como tratamos os seus dados pessoais.', ['<a href="index.html">Início</a>', '<span>Privacidade</span>'], '') + f'''
<section class="section"><div class="wrap" style="max-width:820px">
  <p><span class="fill">[A PREENCHER: texto final validado por jurista, de acordo com a legislação moçambicana aplicável]</span></p>
  <h3>1. Que dados recolhemos</h3><p>Nome, telefone/WhatsApp, email, localidade e as informações que nos envia no formulário de orçamento (incluindo ficheiros anexos).</p>
  <h3>2. Para que usamos</h3><p>Exclusivamente para responder ao seu pedido, preparar propostas e acompanhar o serviço. Não vendemos nem cedemos os seus dados a terceiros.</p>
  <h3>3. Durante quanto tempo</h3><p>Os pedidos são guardados durante <span class="fill">[A PREENCHER: ex. 3 anos]</span> e depois eliminados.</p>
  <h3>4. Os seus direitos</h3><p>Pode pedir acesso, correcção ou eliminação dos seus dados através de mqs@matolaquickservice.co.mz.</p>
  <h3 id="cookies">5. Cookies</h3><p>Usamos cookies de medição (Google Analytics) e de publicidade (Meta Pixel) apenas se aceitar no aviso de cookies. Pode recusar sem perder nenhuma funcionalidade do site.</p>
  <h3 id="termos">6. Termos de uso</h3><p>Os preços e imagens apresentados são indicativos. Propostas e condições finais são confirmadas por escrito pela MQS. <span class="fill">[A PREENCHER]</span></p>
</div></section>
''' + footer()
write('privacidade.html', priv)
