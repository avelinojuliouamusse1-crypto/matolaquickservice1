/* =========================================================
   MQS — script único do site (JavaScript simples, sem bibliotecas)
   Tudo o que a empresa pode querer mudar está em MQS_CONFIG.
   ========================================================= */

const MQS_CONFIG = {
  whatsapp: '258843113110',                    // Número WhatsApp (sem + nem espaços)
  horario: { abre: 8, fecha: 17, sabadoFecha: 12, dias: [1, 2, 3, 4, 5, 6] }, // Seg–Sex 8h–17h · Sáb 8h–12h (0=domingo)
  // Emails que recebem cada tipo de pedido (um ou vários, separados por vírgula).
  // No site final (WordPress) isto fica no painel "MQS — Definições".
  emails: {
    INT: 'mqs@matolaquickservice.co.mz',       // Mobiliário & Interiores   [A PREENCHER]
    ELE: 'mqs@matolaquickservice.co.mz',       // Eletrodomésticos          [A PREENCHER]
    ESC: 'mqs@matolaquickservice.co.mz',       // Escritório & Institucional[A PREENCHER]
    LOG: 'mqs@matolaquickservice.co.mz',       // Logística & Transporte    [A PREENCHER]
    PEC: 'mqs@matolaquickservice.co.mz',       // Peças Auto                [A PREENCHER]
    FOR: 'mqs@matolaquickservice.co.mz',       // Fornecedor / Institucional[A PREENCHER]
    copia: 'mqs@matolaquickservice.co.mz'      // Cópia de todos os pedidos
  },
  // Endereço que recebe o formulário. Deixar vazio = modo demonstração (não envia).
  // Ex.: 'https://formspree.io/f/XXXX' ou o endpoint do WordPress/Fluent Forms.
  formEndpoint: ''
};

const $ = (s, el = document) => el.querySelector(s);
// Idioma da página: <html lang="en"> usa os textos em inglês
const EN = document.documentElement.lang === 'en';
const T = (pt, en) => (EN ? en : pt);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

/* ---------- Cabeçalho ---------- */
const onScroll = () => document.body.classList.toggle('is-scrolled', window.scrollY > 30);
onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

const burger = $('.burger');
if (burger) burger.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  burger.setAttribute('aria-expanded', open);
});
// fechar o menu do telemóvel ao escolher uma ligação
$$('.nav a').forEach(a => a.addEventListener('click', () => { document.body.classList.remove('menu-open'); if (burger) burger.setAttribute('aria-expanded', 'false'); }));

$$('.nav__drop').forEach(drop => {
  const btn = $('button', drop);
  const close = () => { drop.removeAttribute('data-open'); btn.setAttribute('aria-expanded', 'false'); };
  btn.addEventListener('click', e => {
    e.stopPropagation();
    const open = drop.toggleAttribute('data-open');
    btn.setAttribute('aria-expanded', open);
  });
  if (matchMedia('(hover: hover) and (min-width: 1101px)').matches) {
    drop.addEventListener('mouseenter', () => { drop.setAttribute('data-open', ''); btn.setAttribute('aria-expanded', 'true'); });
    drop.addEventListener('mouseleave', close);
  }
  document.addEventListener('click', e => { if (!drop.contains(e.target)) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
});

/* ---------- Barra de promoção (some depois da data de fim ou ao fechar) ---------- */
const promo = $('.promo');
if (promo) {
  const end = promo.dataset.end ? new Date(promo.dataset.end + 'T23:59:59') : null;
  let closed = false; try { closed = sessionStorage.getItem('mqs-promo') === promo.dataset.id; } catch (e) {}
  if ((end && end < new Date()) || closed) promo.hidden = true;
  const pc = $('.promo__close', promo);
  if (pc) pc.addEventListener('click', () => {
    promo.hidden = true; try { sessionStorage.setItem('mqs-promo', promo.dataset.id); } catch (e) {}
  });
}

/* ---------- WhatsApp: mensagem conforme a página ---------- */
function waLink(text) { return `https://wa.me/${MQS_CONFIG.whatsapp}?text=${encodeURIComponent(text)}`; }
const pageMsg = document.body.dataset.wa || T('Olá MQS, vi o vosso site e gostaria de mais informações.', 'Hello MQS, I saw your website and would like more information.');
$$('[data-wa-link]').forEach(a => {
  a.href = waLink(a.dataset.waLink || pageMsg);
  a.target = '_blank'; a.rel = 'noopener';
  a.addEventListener('click', () => track('whatsapp_click', { page: location.pathname }));
});
const waTip = $('.wa-float__tip small');
if (waTip) {
  const now = new Date(), h = now.getHours(), H = MQS_CONFIG.horario;
  const aberto = H.dias.includes(now.getDay()) && h >= H.abre && h < (now.getDay() === 6 ? H.sabadoFecha : H.fecha);
  waTip.textContent = aberto ? T('Estamos online — resposta rápida', 'We are online — quick reply') : T('Deixe mensagem — respondemos no próximo dia útil', 'Leave a message — we reply next business day');
  const wf = $('.wa-float');
  if (wf) { setTimeout(() => wf.classList.add('show-tip'), 4000); setTimeout(() => wf.classList.remove('show-tip'), 11000); }
}

/* ---------- Vídeo do hero: não carrega em poupança de dados / movimento reduzido ---------- */
$$('video[data-autoplay]').forEach(v => {
  const saveData = navigator.connection && navigator.connection.saveData;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (saveData || reduce) { v.removeAttribute('autoplay'); v.pause(); return; }
  v.muted = true; v.play().catch(() => {});
});

/* ---------- Reels (vídeos verticais): tocar ao passar / tocar ---------- */
$$('.reel').forEach(r => {
  const v = $('video', r);
  const play = () => { v.play().catch(() => {}); r.classList.add('is-playing'); track('video_play', { video: v.dataset.name }); };
  const stop = () => { v.pause(); r.classList.remove('is-playing'); };
  // passar o rato só em computadores; no telemóvel um toque toca / pára
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    r.addEventListener('mouseenter', play);
    r.addEventListener('mouseleave', stop);
  }
  r.addEventListener('click', () => (v.paused ? play() : stop()));
  r.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); v.paused ? play() : stop(); } });
});

/* ---------- Vídeo institucional (só carrega ao clicar) ---------- */
$$('.vframe__btn').forEach(btn => btn.addEventListener('click', () => {
  const frame = btn.parentElement;
  if (btn.dataset.youtube) {
    frame.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${btn.dataset.youtube}?autoplay=1&rel=0" title="${T('Vídeo MQS', 'MQS video')}" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
  } else {
    const v = $('video', frame); v.controls = true; v.muted = false; v.play(); btn.remove();
  }
  track('video_play', { video: 'institucional' });
}));

/* ---------- Filtro de projectos / destaques ---------- */
$$('[data-filter-group]').forEach(group => {
  const target = $(group.dataset.filterGroup);
  $$('button', group).forEach(b => b.addEventListener('click', () => {
    $$('button', group).forEach(x => x.setAttribute('aria-pressed', 'false'));
    b.setAttribute('aria-pressed', 'true');
    const f = b.dataset.filter;
    $$('[data-cat]', target).forEach(card => { card.hidden = !(f === 'all' || card.dataset.cat.split(' ').includes(f)); });
  }));
});

/* ---------- Contagem decrescente das promoções ---------- */
$$('[data-countdown]').forEach(el => {
  const end = new Date(el.dataset.countdown + 'T23:59:59');
  const tick = () => {
    let s = Math.max(0, (end - new Date()) / 1000);
    const d = Math.floor(s / 86400); s -= d * 86400;
    const h = Math.floor(s / 3600); s -= h * 3600;
    const m = Math.floor(s / 60);
    el.innerHTML = `<div><b>${d}</b><span>${T('dias', 'days')}</span></div><div><b>${h}</b><span>${T('horas', 'hours')}</span></div><div><b>${m}</b><span>min</span></div>`;
  };
  tick(); setInterval(tick, 30000);
});
// Destaques com data "até" no passado ficam marcados como terminados
$$('[data-until]').forEach(card => {
  if (new Date(card.dataset.until + 'T23:59:59') < new Date()) {
    card.classList.add('is-ended');
    const t = $('.hl__type', card); if (t) t.textContent = T('Terminada', 'Ended');
  }
});

/* ---------- Formulários de orçamento ---------- */
const DIV_LABEL = EN
  ? { INT: 'Custom Furniture & Interiors', ELE: 'Home Appliances', ESC: 'Office & Institutional', LOG: 'Logistics & Transport', PEC: 'Auto Parts', FOR: 'Supplier / Institutional', CAT: 'Catalogue' }
  : { INT: 'Mobiliário & Interiores', ELE: 'Eletrodomésticos', ESC: 'Escritório & Institucional', LOG: 'Logística & Transporte', PEC: 'Peças Auto', FOR: 'Fornecedor / Institucional', CAT: 'Catálogo' };

$$('form[data-mqs-form]').forEach(form => {
  const sel = $('[name="servico"]', form);
  const params = new URLSearchParams(location.search);

  // Mostrar só os campos da divisão escolhida
  const sync = () => {
    const v = sel ? sel.value : form.dataset.mqsForm;
    $$('.cond', form).forEach(c => {
      const on = c.dataset.for.split(' ').includes(v);
      c.hidden = !on;
      $$('input, select, textarea', c).forEach(i => { i.disabled = !on; });
    });
  };
  if (sel) {
    const pre = params.get('servico');
    if (pre && $(`option[value="${pre}"]`, sel)) sel.value = pre;
    sel.addEventListener('change', sync);
  }
  // Pré-preencher detalhe (ex.: ?linha=Cozinha em L)
  const linha = params.get('linha'); const desc = $('[name="descricao"]', form);
  if (linha && desc && !desc.value) desc.value = `${T('Interesse', 'Interest')}: ${linha}\n`;
  // Guardar origem (Google, Facebook, Instagram…) num campo oculto
  const origem = $('[name="origem"]', form);
  if (origem) origem.value = params.get('utm_source') || (document.referrer ? new URL(document.referrer).hostname : 'directo');
  sync();

  form.addEventListener('submit', async e => {
    e.preventDefault();
    const hp = $('.hp input', form); if (hp && hp.value) return; // anti-spam (campo-isca)

    // Validação simples
    let ok = true;
    $$('[required]', form).forEach(i => {
      if (i.disabled) return;
      const f = i.closest('.field');
      const bad = i.type === 'checkbox' ? !i.checked : !i.value.trim() || (i.type === 'email' && i.value && !/^\S+@\S+\.\S+$/.test(i.value));
      if (f) f.classList.toggle('is-invalid', bad);
      if (bad) ok = false;
    });
    if (!ok) { const bad = $('.is-invalid input, .is-invalid select, .is-invalid textarea, [required]:invalid', form); if (bad) bad.focus(); return; }

    const div = sel ? sel.value : form.dataset.mqsForm;
    const ref = `MQS-${div}-${new Date().getFullYear()}-${String(Date.now()).slice(-5)}`;
    const data = new FormData(form);
    data.append('referencia', ref);
    data.append('divisao', DIV_LABEL[div] || div);
    data.append('enviar_para', [MQS_CONFIG.emails[div], MQS_CONFIG.emails.copia].filter(Boolean).join(','));

    const btn = $('[type="submit"]', form); btn.disabled = true; btn.textContent = T('A enviar…', 'Sending…');
    if (MQS_CONFIG.formEndpoint) {
      try { await fetch(MQS_CONFIG.formEndpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } }); }
      catch (err) { console.warn('Envio falhou; o cliente pode continuar pelo WhatsApp.', err); }
    }
    track('generate_lead', { divisao: div });

    // Resumo para continuar no WhatsApp
    const nome = data.get('nome') || '';
    const resumo = T(`Olá MQS, sou ${nome}. Acabei de enviar um pedido pelo site.\nReferência: ${ref}\nServiço: ${DIV_LABEL[div]}\n`, `Hello MQS, I am ${nome}. I have just sent a request through the website.\nReference: ${ref}\nService: ${DIV_LABEL[div]}\n`) + (data.get('descricao') || '').slice(0, 300);
    const box = $('.success', form.parentElement);
    $('.ref', box).textContent = ref;
    $('[data-wa-success]', box).href = waLink(resumo);
    form.hidden = true; box.classList.add('is-on');
    box.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });

  $$('input, select, textarea', form).forEach(i => i.addEventListener('input', () => { const f = i.closest('.field'); if (f) f.classList.remove('is-invalid'); }));
});

/* ---------- Aviso de cookies (Analytics/Pixel só carregam após "Aceitar") ---------- */
const cookies = $('.cookies');
let consent = null; try { consent = localStorage.getItem('mqs-cookies'); } catch (e) {}
if (cookies && !consent) cookies.hidden = false;
$$('[data-cookies]').forEach(b => b.addEventListener('click', () => {
  try { localStorage.setItem('mqs-cookies', b.dataset.cookies); } catch (e) {}
  cookies.hidden = true;
  if (b.dataset.cookies === 'sim') loadAnalytics();
}));
if (consent === 'sim') loadAnalytics();
function loadAnalytics() {
  // [A PREENCHER: ID do Google Analytics 4 e do Meta Pixel] — colar aqui os scripts oficiais.
}
function track(name, params) {
  if (window.gtag) window.gtag('event', name, params);
  if (window.fbq) window.fbq('track', name === 'generate_lead' ? 'Lead' : 'Contact', params);
}

/* ---------- Animação de entrada ---------- */
const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(en => {
  if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
}), { rootMargin: '0px 0px -8% 0px' }) : null;
$$('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('is-in'));

/* ---------- Ano no rodapé ---------- */
$$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
