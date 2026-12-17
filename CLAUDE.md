# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a multilingual Jekyll website for Mirigi, a digital concierge service for condominiums. The site showcases features and customer testimonials in English, Spanish, and French. It's built using Jekyll with a Bootstrap-based theme and Docker deployment.

## Sibling reference repositories (read-only, for grounding marketing claims)

When fact-checking or extending any feature/FAQ/copy, ground claims against the actual implementation. The three sibling repos cover the three product surfaces:

| Repo | Path (local sibling) | Tech | Use it to verify... |
|---|---|---|---|
| **Backend** | `/home/fede/repos/mirigi/src/mirigi-backend/` | Python (`app/`) | Source of truth. Endpoints, business logic, state machines, AI tools (FIXME: `app/resident/ws/v2/ai_chat.py` and the `mirigi_*` tools are not in the Nov 2026 checkout; locate them before grounding Miri claims), event constants, schema, all real capabilities. Search `app/staff/`, `app/resident/`, `app/model/` for grounding. |
| **Resident frontend** | `/home/fede/repos/mirigi/src/mirigi-frontend/` | React | What residents see/do. Use to verify the resident-side UI for any feature claim. |
| **Staff portal** | `/home/fede/repos/mirigi/src/mirigi-staff/` | React 19 + Vite + TypeScript + Tailwind v4, runs on `:3001`, see `src/pages/` and `src/api/` | What staff and management see/do. Use to verify staff-console claims (operations dashboards, reports, valet queue, package log, role-based access). |

**Grounding rule:** if a claim names a specific capability, such as "residents can ask Miri to book the amenity", "the staff console flags packages for pickup", or "boards run custom reports on demand", open the matching repo and verify the endpoint/page/tool exists before publishing. If it doesn't, soften the claim or remove it. The fact-check agents dispatched from this repo have explicit access to all three paths above.

## Marketing Copy Rules

### Sell the story, keep the detail for the demo

- Lead with the core experience, the problem it solves and the strongest selling points. Explain why the feature matters to residents, staff or management.
- Keep feature descriptions brief and easy to scan. Prefer a few short paragraphs over an exhaustive capability list.
- Describe outcomes without revealing operational recipes, hidden conveniences, configuration rules or step-by-step workflows that others could copy. Ground claims in the implementation, but use that research to ensure accuracy, not to publish every detail.
- Use a simple example only when it helps tell the story. Save detailed workflows and setup explanations for a private demo or product documentation.
- Apply this approach to summaries, homepage copy, brochures, proposals and translations as well as feature-page bodies. Stay specific enough to be credible, without turning marketing copy into a manual.
- FAQs live in the per-language catalog `_data/faq/<lang>.yml`; how it works (tags, files, check script) is in `_data/faq/CLAUDE.md`.
- Exception, FAQs only: FAQ answers (the per-language catalogs in `_data/faq/<lang>.yml`, kept in sync with `scripts/check-faq.py`) may state **what** Mirigi can do: capabilities, limits, channels, who sees what, and direct yes/no answers such as "Can bookings be limited per apartment? Yes, each building sets its own rules." Every such answer must be verified in the sibling repos. FAQs still never publish **how**: configuration steps, setting names, rule combinations, step-by-step workflows or internal conveniences. Those stay for the demo and the product documentation.

### Natural writing

Apply these rules to all website copy and translations, including feature pages, FAQs, customer pages, brochures and proposals:

- Write like a person explaining the service to another person. Use familiar words, direct sentences and concrete examples of what residents and staff can do.
- Avoid AI-style language: generic slogans, inflated claims, stock transitions, repetitive sentence patterns and unnecessary jargon. Avoid filler such as "seamlessly", "leverage", "unlock the potential" and "revolutionize". Explain the actual benefit instead.
- Do not use em dashes or pairs of dashes or hyphens to insert an aside into a sentence. Use commas, parentheses or a separate sentence instead. Normal hyphens within words and dashes in code are unaffected.
- Use bold sparingly. Do not turn every paragraph into a slogan followed by an explanation, or repeat the same benefit in slightly different words.
- AI-style phrasing is allowed only when deliberately simulating Miri's dialogue, such as an example conversation. The surrounding marketing copy must still follow these rules.
- Before finishing, reread the text for natural phrasing, repetition, vague claims and dash-delimited asides. Apply the same review to every translated version.

### Spanish is rioplatense (Uruguayan)

All Spanish copy (`es/`, `collections/_*/es/`, `_data/es.yml`, brochure, proposals) is written in Uruguayan rioplatense Spanish, as a Uruguayan would write it, not neutral or Spain Spanish:

- Voseo for every direct address to the reader and in Miri's dialogues: "agendá una demo", "escribinos", "conocé", "pedile a Miri", "¿Querés que...?". Never "usted"/"ustedes" forms ("Descubra", "Contáctenos", "Únase"), never "tú".
- Local vocabulary: apartamento (not departamento/piso), auto (not coche/carro), gastos comunes (not expensas/cuotas), portería and portero, administradora or administrador (the property manager), copropietarios, asamblea de copropietarios, comisión administradora (the board), amenities (not amenidades), celular (not móvil), estacionamiento/garaje, barbacoa, reservar el salón.
- "Ustedes" is the plural (never "vosotros").
- Keep it professional and sober: voseo does not mean slang or lunfardo.
- Exception: front matter `keywords` may keep other-market search terms (expensas, amenidades, consorcios, aplicación móvil) so the pages still rank outside Uruguay. Visible copy never uses them.

**Never mention technical internals on feature pages, customer pages, brochures, or proposals.** The audience is luxury condominium boards, property managers and residents, not developers. Describe the *experience* (what the user sees and gets), not the *mechanism* (how the code does it).

When summarizing or fact-checking content, replace technical names with the user-visible behavior they enable:

| Internal / technical term | User-facing replacement |
|---|---|
| MQTT, WebSocket, long-polling | "real-time updates" / "live notifications" |
| Twilio, SMS provider names | "SMS" |
| Cordova, Capacitor, React Native (framework) | "companion app" / "branded mobile app" |
| MJPEG, RTSP, ONVIF, HLS, HTTP video endpoint | "video streams" |
| OAuth, OAuth 2.0, OAuth pairing, SSO protocol names | "pairs securely" / "secure API" |
| RSA, PKCS, JWT, signed JWT | "cryptographically signed" / "secure" |
| S3, blob storage, CDN | "secure storage" |
| MIME, multipart, base64 | omit, or "file upload" |
| HTTP, REST, JSON, GraphQL | "secure API" / "integration" |
| SQL query, database query, raw query | "fully customizable" / "tailored to the property" / "defined per building"; do not name the authoring mechanism |
| Prosis, administracion.com.uy (vendor) | "the administrator's accounting platform" |
| BLI, BeoLiving Intelligence (technical name) | "smart-home controller" (when audience won't recognize BLI). BLI/Khimo OK on the home automation page itself, they are brand-marketed by Bang & Olufsen and recognized by integrators. |
| Axis (camera brand), specific camera models | "IP cameras" |

**Always-forbidden** (regardless of context: off-brand or false):
- Alexa (no real integration in code)
- Prosis / administracion.com.uy (keep accounting generic)
- Axis (no exclusive camera brand lock-in)

**Always-OK technical terms** (widely understood, marketing-friendly):
- Markdown, CSV, PDF, QR code, two-factor authentication / 2FA

**When in doubt:** "Residents are notified the moment their car is ready" beats "the system pushes an MQTT event on state change".

## Development Commands

### Primary Development Workflow
```bash
# Build and serve using Docker (recommended)
docker build -t mirigi-jekyll-site .
docker run -v $(pwd):/usr/src/app -p 4000:4000 mirigi-jekyll-site

# Or use the Makefile (requires docker image to be built first)
make serve

# For frontend asset development (SCSS/JS changes)
npm install
npm run start        # Runs gulp watch with BrowserSync on port 3000
```

### Build Commands
```bash
make all            # Build frontend assets using gulp (runs npm install if needed)
gulp build          # Build CSS/JS assets and copy vendor dependencies
gulp css            # Compile SCSS only
gulp vendor         # Copy node_modules dependencies to /vendor/
```

## Architecture & Structure

### Multilingual Setup
- **Languages**: English (en), Spanish (es), French (fr), Brazilian Portuguese (pt), Italian (it)
- **Collections**: Features (`_features`) and Customers (`_customers`)
- **URL structure**: 
  - English: `/en/features/`, `/en/customers/`
  - Spanish: `/es/funcionalidades/`, `/es/clientes/`  
  - French: `/fr/caracteristiques/`, `/fr/clients/`
  - Brazilian Portuguese: `/pt/recursos/`, `/pt/clientes/`
  - Italian: `/it/funzionalita/`, `/it/clienti/`

### Key Directories
- `collections/_features/[lang]/` - Feature descriptions (en, es, fr, pt, it subdirectories)
- `collections/_customers/[lang]/` - Customer testimonials (en, es, fr, pt, it subdirectories)
- `_layouts/` - Jekyll layout templates (feature.html, customer.html, index.html)
- `_includes/` - Reusable components (header.html, footer.html, feature_div.html)
- `_data/[lang].yml` - UI labels and translations, accessed via `site.data[page.lang]`
- `scss/` - SASS source files (entry point: `grayscale.scss`; brochure styles: `_brochure.scss`)
- `img/` and `img_mirigi/` - Static images

### Layout Hierarchy
- `default.html`: base with navigation/footer
- `defaultcontent.html`: extends default with content-specific styling
- `feature.html`, `customer.html`: collection item pages
- `index.html`, `index_slide.html`: homepage variants
- `brochure.html`: static marketing brochure (print-optimized, standalone)
- `proposal-builder.html`: interactive proposal form (standalone, no nav)
- `proposal.html`: printable proposal output (standalone, no nav)
- `post.html`: blog layout

### Content Management
Features and customers are Jekyll collections. Each content piece requires this frontmatter:

```yaml
---
title: "Feature Name"
image: "/img_mirigi/feature-image.jpg"
layout: feature  # or "customer"
description: "Short description for SEO"
keywords: keyword1, keyword2, keyword3
image_credits: '@<a href="url">author</a>'  # optional
---
```

The `lang` and `permalink` are auto-set by `_config.yml` defaults based on file path.

### Frontend Build Process
- Gulp compiles SCSS from `scss/` to `css/` (both expanded and minified versions)
- Gulp copies vendor dependencies from `node_modules/` to `vendor/` directory (not linked, enables offline serving)
- BrowserSync serves on port 3000 with live reload during `gulp watch`
- Jekyll serves on port 4000 in Docker container
- No test suite exists; the codebase relies on browser API stability

### Multilingual Content Pattern
When adding content, create the same file (same filename) in all five language directories:
- `collections/_features/en/my-feature.md`
- `collections/_features/es/my-feature.md`
- `collections/_features/fr/my-feature.md`
- `collections/_features/pt/my-feature.md`
- `collections/_features/it/my-feature.md`

## Brochure System

`brochure.html` is a static, print-optimized marketing brochure (US Letter, 8.5"×11"). Styled by `scss/_brochure.scss` with luxury typography (Playfair Display, Montserrat) and a dark charcoal/pearl/gold palette.

Key SCSS variables:
```scss
$print-page-height: 11in
$print-page-width: 8.5in
$print-margin: 0.5in
$brochure-dark-bg: #58595b
$brochure-light-bg: #f5f5f5
```

Key CSS classes:
- `.brochure-page`: page wrapper with min-height 10in
- `.brochure-feature`: flex row, 40% image / 60% text; `.reverse` flips layout
- `.brochure-customers`: 2-column grid
- `@media print`: enforces exact dimensions, forces color (`-webkit-print-color-adjust: exact`), hides UI buttons

The same CSS framework and components (`_includes/brochure_feature.html`, `_includes/brochure_customer.html`) are reused in `proposal.html` for dynamic proposals.

### Server-rendered brochure PDF (GitHub Actions)
The brochure is published as a downloadable, multi-page PDF, **not** browser print-to-PDF (which clipped to one page). `.github/workflows/pages.yml` builds Jekyll, then `scripts/render-brochure-pdf.js` renders `/brochure.html`, `/es/brochure.html`, `/fr/brochure.html`, `/pt/brochure.html`, `/it/brochure.html` in headless Chromium (print emulation, `preferCSSPageSize`, Letter) to `_site/downloads/brochure-{en,es,fr,pt,it}.pdf`, ghostscript-compressed (~1.5 MB). The footer + brochure "Download Brochure" links point at those files. Pages **Source is "GitHub Actions"** (`build_type: workflow`), the legacy branch build is retired; the workflow writes `_site/CNAME` (`mirigi.com`) to keep the custom domain. Rollback: Settings → Pages → Source → "Deploy from a branch".

The brochure's last page carries a build stamp (`date · 4-char git sha`) from `_data/build.yml`, which the workflow regenerates each run (`_data/build.yml` is gitignored, never commit it).

## Demo Request Modal

A modal lead-capture form (`_includes/demo-modal.html` + `js/demo-form.js`) opens from any `[data-demo-open]` trigger and POSTs to a Google Apps Script Web App (`site.demo_form_endpoint` in `_config.yml`). It is included by `_layouts/index.html`.

**⚠️ Permanent contract, keep `?demo=1` and `#demo` supported.** `js/demo-form.js` auto-opens the modal when the URL has `?demo=1` or `#demo` (see `maybeAutoOpen`). **Printed and distributed brochure QR codes permanently encode `https://mirigi.com/?demo=1` (and `/es/`, `/fr/`, `/pt/`).** Those codes can never be edited after printing, so this query-string/hash trigger must keep opening the form indefinitely. If you refactor the modal, preserve this behavior. Worst case (JS disabled) must still land gracefully on the homepage, so the parameter form (landing + `?demo=1`) is deliberately chosen over a dedicated `/demo/` page.

## Proposal System

The site includes a sales proposal generator system that allows salespeople to create customized PDF proposals for buildings.

### JS Module Roles
- `js/proposal-crypto.js`: HMAC-SHA256 authentication + AES-GCM encryption/decryption; renders login modal with blur-locked UI
- `js/proposal-storage.js`: IndexedDB persistence; save/load/delete proposals; generates encrypted share URLs
- `js/proposal-utils.js`: `ProposalURLBuilder`/`ProposalURLParser` classes; HTML escaping; feature slug lookup; clipboard operations

### Proposal Output Sections (proposal.html)
Decrypts `?d=` URL parameter and dynamically renders:
1. Cover (building name, tagline, salesperson, date)
2. About Mirigi
3. Highlighted features (2/page, alternating left-right layout)
4. Compact features grid (non-highlighted features)
5. Pricing (platform + one-time services)
6. Terms (timeline, notes, valid-until)
7. Customers grid
8. Next Steps / Contact

### Authentication & Encryption Method

The proposal system uses a key-based authentication with encrypted URL parameters:

```
Authentication Flow:
1. User enters symmetric key (only the user knows it - NOT stored in code)
2. localStoredKey = HMAC-SHA256(symmetricKey, SALT)
3. accessHash = HMAC-SHA256(localStoredKey, SALT)
4. Verify: accessHash === ACCESS_HMAC (pre-calculated constant in code)
5. encryptionKey = HMAC-SHA256(localStoredKey, "encrypt") - for AES encryption

SALT = "mirigi is the best smartbuilding solution"
ACCESS_HMAC = "c5a1de2293c3aed54d86479d5e8df92a685a97aadcde11563491a7fc8d17af5c"
```

**Security properties:**
- The symmetric key is NEVER stored anywhere - only the user knows it
- Only ACCESS_HMAC (double-hashed) is in code - cannot reverse to get the key
- localStoredKey (single-hashed) stored in localStorage after login
- Double HMAC prevents rainbow table attacks
- AES-GCM encryption with random IV for URL data
- URL format: `proposal.html?d=<encrypted_base64_data>` - opaque to users

**Key derivation:**
```javascript
// Login verification (symmetric key only exists in user's memory)
localStoredKey = HMAC(userEnteredKey, SALT)
accessHash = HMAC(localStoredKey, SALT)
isValid = (accessHash === ACCESS_HMAC)  // ACCESS_HMAC is pre-calculated constant

// Encryption key derivation
encryptionKey = HMAC(localStoredKey, "encrypt")  // Used for AES-GCM
```

**To change the access key:** Calculate new ACCESS_HMAC offline:
```bash
node -e "
const crypto = require('crypto');
const SALT = 'mirigi is the best smartbuilding solution';
const newKey = 'YOUR_NEW_KEY';
const localKey = crypto.createHmac('sha256', SALT).update(newKey).digest('hex');
const ACCESS_HMAC = crypto.createHmac('sha256', SALT).update(localKey).digest('hex');
console.log('ACCESS_HMAC:', ACCESS_HMAC);
"
```

### Proposal Builder Pages
All five language versions use the shared layout with just frontmatter:
- `proposal-builder.html` (en)
- `es/proposal-builder.html` (es)
- `fr/proposal-builder.html` (fr)
- `pt/proposal-builder.html` (pt)
- `it/proposal-builder.html` (it)

### Login Translations
Login UI strings are in `_data/[lang].yml`:
- `login_title`, `login_subtitle`, `login_placeholder`
- `login_button`, `login_error`, `logout`
