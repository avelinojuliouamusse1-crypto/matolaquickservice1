# Matola Quick Service (MQS) — Website

Protótipo do site institucional, portfólio e pedidos de orçamento da **Matola Quick Service, LDA** (Matola, desde 2003),
em **português e inglês**. HTML + CSS + JavaScript simples, sem frameworks.

## Pastas

| Pasta / ficheiro | Conteúdo |
|---|---|
| `site/` | O site pronto a publicar (PT na raiz, EN em `site/en/`). Ver `site/LEIA-ME.md`. |
| `ferramentas/` | Scripts Python que geram as páginas PT e EN (`gerar-paginas.py`, `gerar-en.py`, `traducao-en.json`). |
| `MQS-Especificacao-Tecnica-Site.pdf` | Especificação técnica e guia para o desenvolvedor (versão HTML ao lado). |
| `COMO-PUBLICAR.md` | Como publicar (Netlify, cPanel, GitHub Pages). |

## Ver localmente

```bash
python -m http.server 8765 --directory site
```

Abrir `http://localhost:8765`.

## Gerar de novo

```bash
python ferramentas/gerar-paginas.py site
python ferramentas/gerar-en.py site ferramentas/traducao-en.json
```

## Funcionalidades principais

- 5 divisões: Mobiliário & Interiores, Eletrodomésticos, Escritório & Institucional, Logística & Transporte, Peças Auto
- Formulário de orçamento com campos por serviço, referência do pedido e continuação no WhatsApp
- Destaques (promoções, eventos, acção social), vídeos de obras reais, marcas e clientes
- Versão inglesa completa, WhatsApp flutuante, SEO, aviso de cookies

Configuração (WhatsApp, emails por área, endereço dos formulários): topo de `site/assets/js/main.js`.
