# Como publicar o site MQS

O ficheiro **`MQS-site-hospedagem.zip`** contém apenas o que vai para o servidor (as páginas em português, a pasta `en/`, as imagens, os vídeos, o CSS e o JS). Não leva documentos internos.

> Antes de publicar para o público: ligar o formulário (`formEndpoint` em `assets/js/main.js`), rever os pontos amarelos `[A PREENCHER]` e confirmar as licenças das imagens. Para mostrar o site só a algumas pessoas, a Opção A serve tal como está.

---

## Opção A — Link para partilhar em 2 minutos (grátis, Netlify Drop)

Ideal para mostrar o site à direcção, a clientes ou ao desenvolvedor.

1. Extrair `MQS-site-hospedagem.zip` para uma pasta (ex.: `MQS-site`).
2. Abrir **https://app.netlify.com/drop** no navegador.
3. Arrastar a **pasta** `MQS-site` para a página.
4. Em segundos aparece um link do tipo `https://nome-aleatorio.netlify.app`. Já pode partilhar no WhatsApp ou por email.
5. (Opcional) Criar uma conta grátis para guardar o site, mudar o nome do link ou ligar o domínio `matolaquickservice.co.mz`.

Os ficheiros `_headers` e `404.html` já estão preparados para a Netlify.

---

## Opção B — Alojamento próprio com cPanel (domínio da empresa)

1. Entrar no **cPanel** do alojamento → **Gestor de Ficheiros** → pasta **`public_html`**.
2. Clicar em **Carregar** e enviar `MQS-site-hospedagem.zip`.
3. Clicar com o botão direito no ZIP → **Extrair**. O `index.html` tem de ficar directamente dentro de `public_html`, e não numa subpasta.
4. Activar o certificado **SSL** (cPanel → *SSL/TLS Status* ou *Let's Encrypt*).
5. Abrir `https://matolaquickservice.co.mz` e testar.

O ficheiro `.htaccess` já trata do HTTPS obrigatório, da segurança, da cache e da página 404. Se o ficheiro `.htaccess` não aparecer, activar "Mostrar ficheiros ocultos" no Gestor de Ficheiros.

---

## Opção C — GitHub Pages (grátis, para o desenvolvedor)

Criar um repositório, carregar o conteúdo do ZIP e activar *Settings → Pages → Branch: main / root*.

---

## Depois de publicar

| Tarefa | Onde |
|---|---|
| Registar o site no Google | Google Search Console → enviar `https://matolaquickservice.co.mz/sitemap.xml` |
| Google Maps / Perfil da Empresa | Confirmar morada e horário (Seg–Sex 8h–17h · Sáb 8h–12h) |
| Formulário a enviar emails | `assets/js/main.js` → `formEndpoint` (ex.: Formspree) |
| Estatísticas | `assets/js/main.js` → `loadAnalytics()` (GA4 / Meta Pixel) |
| Se o domínio final for outro | Trocar `matolaquickservice.co.mz` em `sitemap.xml`, `robots.txt` e no `<head>` das páginas |
