<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/editorial-dark.svg">
  <img alt="Bobby Fajar Christian — web developer, music producer and creator of Limaraya" src="./assets/editorial-light.svg" width="100%">
</picture>

I'm a web developer and music producer from Indonesia. My work spans browser-based products, interface design and independent music. I created [Limaraya](https://limaraya.com/) as a home for these interests, with software and creative work sharing the same studio.

[**Portfolio**](https://limaraya.com/) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/bobbyfajarc/) &nbsp;·&nbsp; [Instagram](https://instagram.com/bobby.fch)

## Selected work

Two products available to explore, with different audiences and a shared interest in keeping more control on the user's device.

<a href="https://sirna.limaraya.com/"><img src="./assets/work-sirna.svg" alt="Sirna — illustration of a file before and after redacting sensitive information" width="100%"></a>

### Sirna · File privacy toolkit

[**Open Sirna ↗**](https://sirna.limaraya.com/) &nbsp;·&nbsp; [View source](https://github.com/bobbyfch/sirna)

A browser-based application for cleaning files before sharing them, from everyday screenshots to photos and documents. Its processing pipeline runs on the device rather than sending files to a server.

- **Privacy:** metadata removal, manual redaction and local detection of sensitive information.
- **Everyday utilities:** document scanning, OCR, QR inspection, batch compression and PDF operations.
- **Engineering:** React, TypeScript, Vite, WebAssembly-based inference, service workers and Cloudflare Workers.

<a href="https://sela.limaraya.com/"><img src="./assets/work-sela.svg" alt="Sela Viewer — illustration of an open book with a bookmark" width="100%"></a>

### Sela Viewer · Embeddable reading engine

[**Explore Sela ↗**](https://sela.limaraya.com/) &nbsp;·&nbsp; [SDK releases](https://sela.limaraya.com/releases.json)

A document reader SDK for websites and digital libraries. It supports PDF, EPUB and other document formats, with reading modes, themes and a responsive interface.

- **Integration:** use a script tag or self-host the versioned SDK; no frontend framework required.
- **Reading:** book, single-page and right-to-left modes, with customizable controls.
- **Engineering:** TypeScript, PDF.js, Web APIs and Cloudflare-hosted distribution.

<details>
<summary><strong>See a minimal Sela integration</strong></summary>

```html
<script src="https://sela.limaraya.com/dist/js/sela.min.js"></script>
<button id="read" type="button">Read PDF</button>
<script>
  const reader = new Sela({
    pdfUrl: '/books/example.pdf',
    assetBase: 'https://sela.limaraya.com/dist/',
    theme: 'auto'
  });
  document.querySelector('#read').addEventListener('click', () => reader.open());
</script>
```

Serve your own PDF at the example path and use a pinned SDK release when reproducibility matters.

</details>

## Development toolkit

**Interfaces** — TypeScript, JavaScript, React, Astro, HTML, CSS, Tailwind CSS

**Application & data** — PHP, CodeIgniter, PostgreSQL, MySQL

**Build & delivery** — Node.js, Vite, Git, GitHub, Cloudflare Workers

I use the smallest stack that fits the product. For browser tools, I care especially about local processing, responsive interfaces and the details that make everyday interactions predictable.

## Limaraya / Outside software

I also write and produce music for [**Limaraya**](https://limaraya.com/music/), an independent Indonesian creative project with roots in cinematic pop and indie music.

| Released records | Listen & explore |
| :--- | :--- |
| Spektrum Rasa (2025) | [Music catalogue](https://limaraya.com/music/) |
| Anahata (2026) | [Spotify artist](https://open.spotify.com/artist/0gTusXkU2Q2M0vKTy4LU6a) |

The studio brings together music, visual direction, writing and the digital products above.

---

[limaraya.com](https://limaraya.com/) &nbsp;·&nbsp; [Connect on LinkedIn](https://www.linkedin.com/in/bobbyfajarc/)

<sub>Indonesia · Selected work updated December 2026. Project artwork is illustrative.</sub>
