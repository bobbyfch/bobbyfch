<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/editorial-dark.svg">
  <img alt="Bobby Fajar Christian — web developer, music producer and creator of Limaraya" src="./assets/editorial-light.svg" width="100%">
</picture>

I'm a web developer and music producer from Indonesia. My work spans browser-based products, interface design and independent music. I created [Limaraya](https://limaraya.com/) as a home for these interests, with software and creative work sharing the same studio.

[![Portfolio](https://img.shields.io/badge/Portfolio-263246?style=for-the-badge)](https://limaraya.com/) [![LinkedIn](https://img.shields.io/badge/LinkedIn-263246?style=for-the-badge)](https://www.linkedin.com/in/bobbyfajarc/) [![Instagram](https://img.shields.io/badge/Instagram-603548?style=for-the-badge&logo=instagram&logoColor=FFFFFF)](https://instagram.com/bobby.fch) [![Spotify](https://img.shields.io/badge/Spotify-263246?style=for-the-badge&logo=spotify&logoColor=1ED760)](https://open.spotify.com/artist/0gTusXkU2Q2M0vKTy4LU6a)

## Selected work

Two products available to explore, with different audiences and a shared interest in keeping more control on the user's device.

<a href="https://sirna.limaraya.com/"><img src="./assets/work-sirna.svg" alt="Sirna — illustration of a file before and after redacting sensitive information" width="100%"></a>

### Sirna · File privacy toolkit

[![Open Sirna](https://img.shields.io/badge/Open%20Sirna-1D5BFF?style=for-the-badge)](https://sirna.limaraya.com/) [![Source code](https://img.shields.io/badge/Source%20code-263246?style=for-the-badge&logo=github&logoColor=FFFFFF)](https://github.com/bobbyfch/sirna) [![Sirna GitHub stars](https://img.shields.io/github/stars/bobbyfch/sirna?style=for-the-badge&logo=github&color=263246&labelColor=111113)](https://github.com/bobbyfch/sirna/stargazers)

![On-device processing](https://img.shields.io/badge/On--device%20processing-47586A?style=flat-square) ![Public repository](https://img.shields.io/badge/Public%20repository-47586A?style=flat-square&logo=github&logoColor=FFFFFF)

A browser-based application for cleaning files before sharing them, from everyday screenshots to photos and documents. Its processing pipeline runs on the device rather than sending files to a server.

- **Privacy:** metadata removal, manual redaction and local detection of sensitive information.
- **Everyday utilities:** document scanning, OCR, QR inspection, batch compression and PDF operations.
- **Engineering:** browser-side inference, service workers and edge-hosted static assets.

![React](https://img.shields.io/badge/React-263246?style=flat-square&logo=react&logoColor=61DAFB) ![TypeScript](https://img.shields.io/badge/TypeScript-263246?style=flat-square&logo=typescript&logoColor=8FB8F3) ![Vite](https://img.shields.io/badge/Vite-263246?style=flat-square&logo=vite&logoColor=C4B5FD) ![WebAssembly](https://img.shields.io/badge/WebAssembly-263246?style=flat-square&logo=webassembly&logoColor=B5A4FF) ![Cloudflare Workers](https://img.shields.io/badge/Cloudflare%20Workers-263246?style=flat-square&logo=cloudflareworkers&logoColor=FFAD66)

<a href="https://sela.limaraya.com/"><img src="./assets/work-sela.svg" alt="Sela Viewer — illustration of an open book with a bookmark" width="100%"></a>

### Sela Viewer · Embeddable reading engine

[![Explore Sela](https://img.shields.io/badge/Explore%20Sela-263246?style=for-the-badge)](https://sela.limaraya.com/) [![SDK releases](https://img.shields.io/badge/SDK%20releases-47586A?style=for-the-badge)](https://sela.limaraya.com/releases.json)

![Browser SDK](https://img.shields.io/badge/Browser%20SDK-47586A?style=flat-square) ![Self-hostable](https://img.shields.io/badge/Self--hostable-47586A?style=flat-square)

A document reader SDK for websites and digital libraries. It supports PDF, EPUB and other document formats, with reading modes, themes and a responsive interface.

- **Integration:** use a script tag or self-host the versioned SDK; no frontend framework required.
- **Reading:** book, single-page and right-to-left modes, with customizable controls.
- **Engineering:** Web APIs, document rendering and Cloudflare-hosted distribution.

![TypeScript](https://img.shields.io/badge/TypeScript-263246?style=flat-square&logo=typescript&logoColor=8FB8F3) ![PDF.js](https://img.shields.io/badge/PDF.js-263246?style=flat-square&logo=mozilla&logoColor=FFFFFF) ![Cloudflare Workers](https://img.shields.io/badge/Cloudflare%20Workers-263246?style=flat-square&logo=cloudflareworkers&logoColor=FFAD66)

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

**Interfaces**

![TypeScript](https://img.shields.io/badge/TypeScript-263246?style=for-the-badge&logo=typescript&logoColor=8FB8F3) ![JavaScript](https://img.shields.io/badge/JavaScript-263246?style=for-the-badge&logo=javascript&logoColor=F7DF1E) ![React](https://img.shields.io/badge/React-263246?style=for-the-badge&logo=react&logoColor=61DAFB) ![Astro](https://img.shields.io/badge/Astro-263246?style=for-the-badge&logo=astro&logoColor=FFB4DB) ![HTML5](https://img.shields.io/badge/HTML5-263246?style=for-the-badge&logo=html5&logoColor=FF916F) ![CSS](https://img.shields.io/badge/CSS-263246?style=for-the-badge&logo=css&logoColor=B5A4FF) ![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-263246?style=for-the-badge&logo=tailwindcss&logoColor=38BDF8)

**Application & data**

![PHP](https://img.shields.io/badge/PHP-263246?style=for-the-badge&logo=php&logoColor=C4B5FD) ![CodeIgniter](https://img.shields.io/badge/CodeIgniter-263246?style=for-the-badge&logo=codeigniter&logoColor=FF956F) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-263246?style=for-the-badge&logo=postgresql&logoColor=8FB8F3) ![MySQL](https://img.shields.io/badge/MySQL-263246?style=for-the-badge&logo=mysql&logoColor=8FB8F3)

**Build & delivery**

![Node.js](https://img.shields.io/badge/Node.js-263246?style=for-the-badge&logo=nodedotjs&logoColor=9AD88B) ![Vite](https://img.shields.io/badge/Vite-263246?style=for-the-badge&logo=vite&logoColor=C4B5FD) ![Git](https://img.shields.io/badge/Git-263246?style=for-the-badge&logo=git&logoColor=FF956F) ![GitHub](https://img.shields.io/badge/GitHub-263246?style=for-the-badge&logo=github&logoColor=FFFFFF) ![Cloudflare Workers](https://img.shields.io/badge/Cloudflare%20Workers-263246?style=for-the-badge&logo=cloudflareworkers&logoColor=FFAD66)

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
