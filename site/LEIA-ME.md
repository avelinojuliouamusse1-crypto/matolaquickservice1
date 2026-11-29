# Site MQS — Matola Quick Service (versão HTML + CSS)

Protótipo funcional completo do site, feito em **HTML + CSS + JavaScript simples** (sem bibliotecas nem frameworks).
Serve de base visual e de conteúdo para o desenvolvedor, conforme a *Especificação Técnica do Website v1.0*.

## Como abrir

- Abrir `index.html` no navegador (duplo clique) **ou**
- Servir a pasta: `python -m http.server 8765 --directory site` e abrir `http://localhost:8765`
  (recomendado — os vídeos e o mapa funcionam melhor através de um servidor).

## Estrutura

```
site/
├── index.html              Início
├── sobre.html              Sobre nós (história desde 2003, valores, equipa)
├── mobiliario.html         Divisão 01 — Mobiliário por Medida & Interiores
├── eletrodomesticos.html   Divisão 02 — Eletrodomésticos & Equipamentos
├── institucional.html      Divisão 03 — Escritório & Institucional (+ #fornecedor)
├── logistica.html          Divisão 04 — Logística & Transporte (carta de apresentação)
├── pecas.html              Divisão 05 — Peças & Acessórios Auto
├── projectos.html          Portfólio com filtro + vídeos de obras reais
├── destaques.html          Promoções, eventos, acção social, novidades
├── contacto.html           Formulário de orçamento, contactos, mapa, catálogos (#catalogo)
├── privacidade.html        Privacidade, cookies e termos
├── en/                     Versão inglesa (as mesmas 11 páginas, geradas automaticamente)
├── 404.html                Página de erro "não encontrada"
├── .htaccess, _headers     Segurança e cache (Apache/cPanel e Netlify)
├── robots.txt, sitemap.xml SEO (PT + EN)
├── assets/css/style.css    TODO o visual (cores e fontes no topo, em :root)
├── assets/js/main.js       TODO o comportamento (configuração no topo, em MQS_CONFIG)
├── assets/img/             Imagens optimizadas (WebP)
├── assets/video/           Vídeo do hero + 3 vídeos reais de obras
└── docs/CREDITOS-IMAGENS.txt  Origem de cada imagem
```

## O que já funciona

| Funcionalidade | Onde |
|---|---|
| Botão WhatsApp flutuante com mensagem diferente por página | todas as páginas (`data-wa` no `<body>`) |
| Formulário de orçamento com campos que mudam por serviço (Interiores, Eletro, Escritório, Logística, Peças, Fornecedor) | `#orcamento` |
| Validação, anti-spam (campo-isca), referência do pedido (ex.: `MQS-LOG-2026-12345`), página de sucesso e "Continuar no WhatsApp" | `main.js` |
| Pré-selecção do serviço pelo link: `contacto.html?servico=LOG#orcamento` e `&linha=Cozinha em L` | todos os botões "Pedir orçamento" |
| Vídeo no hero (sem som, loop, com imagem de capa; desliga em poupança de dados) | `index.html` |
| Vídeos de obras reais (tocam ao passar o rato / tocar) | Início, Mobiliário, Projectos |
| Barra de promoção no topo que desaparece sozinha na data de fim | `data-end="2026-12-31"` em cada página |
| Contagem decrescente da promoção | `destaques.html` |
| Filtros de projectos e destaques | `projectos.html`, `destaques.html` |
| Ligação ao Facebook e Instagram + grelha "Siga-nos" | cabeçalho, rodapé, Início, Destaques |
| Aviso de cookies (Analytics/Pixel só carregam depois de aceitar) | `main.js → loadAnalytics()` |
| Menu móvel, mega-menu "Soluções", design responsivo (telemóvel → desktop) | todas |
| SEO base: títulos, descrições, Open Graph, dados estruturados LocalBusiness, sitemap PT/EN | `<head>`, `sitemap.xml` |
| Versão inglesa completa com selector PT/EN em todas as páginas (formulário e WhatsApp também em inglês) | `en/` |
| Logótipos de clientes (Início) e de marcas (Eletrodomésticos) | `assets/img/cliente-*.webp`, `marca-*.webp` |

## Conteúdo em falta — `[A PREENCHER]`

Tudo o que falta está marcado a **amarelo** no site com `[A PREENCHER: …]` (classe CSS `fill`).
Para encontrar tudo: procurar `class="fill"` nos ficheiros HTML (68 pontos).
Principais: links Facebook/Instagram, testemunhos, frota, condições das promoções,
catálogos PDF, vídeo institucional, garantias e prazos. (Já preenchidos: horário, 1500+ projectos, anos 2007/2015/2022, marcas e clientes.)

## Configuração (sem mexer no resto do código)

Em `assets/js/main.js`, no topo:

```js
const MQS_CONFIG = {
  whatsapp: '258843113110',
  emails: { INT: '…', ELE: '…', ESC: '…', LOG: '…', PEC: '…', FOR: '…', copia: '…' },
  formEndpoint: ''   // ← colar aqui o endereço que recebe o formulário
};
```

Links das redes sociais: procurar `href="#"` junto dos ícones Facebook/Instagram (cabeçalho e rodapé).

## Para o desenvolvedor — próximos passos

1. **Envio real dos formulários:** este protótipo não envia email (é HTML estático). Ligar `formEndpoint`
   a um serviço (Formspree, Fluent Forms/WordPress, etc.). O formulário já envia os campos
   `referencia`, `divisao`, `enviar_para` (lista de emails da divisão) e `origem`.
2. **Converter para WordPress** conforme a especificação (tema próprio "mqs" + plugin "mqs-core"):
   cada secção destas páginas corresponde a um *pattern* de blocos; `style.css` passa para o tema.
3. **Fontes:** neste protótipo vêm do Google Fonts (Plus Jakarta Sans nos títulos, Nunito Sans no texto e Fraunces só no logótipo MQS). No site final devem ser
   alojadas no próprio servidor.
4. **Versão EN:** já existe em `en/`. Ao mudar textos em português, actualizar `ferramentas/traducao-en.json` e correr`n   `python ferramentas/gerar-en.py site ferramentas/traducao-en.json` (lista no fim os textos sem tradução).
5. **Analytics:** colar GA4 e Meta Pixel em `loadAnalytics()`. Eventos já disparados:
   `generate_lead`, `whatsapp_click`, `video_play`.

## ⚠ Imagens

- **Reais da MQS** (usar com orgulho): os 3 vídeos de obras, a fachada da loja e as fotos de cozinhas,
  salas de aula, balcão e gabinete da pasta *BASE DE DADOS RECENTES*.
- **Ilustrativas** (produtos, camiões, escritórios): vieram da base de imagens recolhida da internet e
  dos rascunhos. **Antes de publicar**, substituir por fotografias próprias ou confirmar a licença de uso.
  A lista completa com a origem de cada imagem está em `docs/CREDITOS-IMAGENS.txt`.
- O vídeo do hero (`hero-mqs.mp4`) foi montado a partir de fotos — substituir por um vídeo real de 10–20 s
  (MP4, sem som, máx. 6 MB) com o mesmo nome de ficheiro.

## Publicar (partilhar o site)

Ver `COMO-PUBLICAR.md` na pasta principal da entrega. Resumo: o ficheiro `MQS-site-hospedagem.zip`
tem só o que vai para o servidor — extrair para `public_html` (cPanel) ou arrastar para Netlify Drop.