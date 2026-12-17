# FAQ catalog (`_data/faq/`)

Every FAQ on the site comes from these files: the homepage FAQ section and the "Frequently asked questions" block at
the bottom of each feature page. Do not write FAQs inside page bodies: proposals copy each feature page's body, so an
FAQ there would leak into sales proposals.

## Files

One file per language, like the rest of the site: `en.yml`, `es.yml`, `fr.yml`, `pt.yml`, `it.yml`.

```yaml
groups:                      # homepage section headings, in display order
  - id: residents
    title: "Para residentes"
items:
  - id: amenities-waitlist   # same id in every language file
    group: residents         # one of the group ids
    tags: [amenities-reservations]
    q: "¿Qué pasa si el horario que quiero ya está reservado?"
    a: "Podés anotarte en la lista de espera de ese horario. ..."
```

- `id`, `group` and `tags` must be identical in the five files; only `q`, `a` and group `title` are translated.
- English (`en.yml`) is the reference. A question missing from another language is simply not shown on that
  language's pages until it is translated.
- After any edit run `python3 scripts/check-faq.py`: it lists missing translations and fails on duplicate ids, empty
  texts, groups without a title, or group/tags that differ from English.

## Where a question appears (tags)

- `home`: the homepage FAQ, grouped under its `group` heading, also emitted as FAQPage JSON-LD
  (`_includes/structured-data.html`).
- A feature slug (the file name in `collections/_features/<lang>/`, e.g. `valet-parking`, `staff-console`): shown at
  the bottom of that feature page.
- A question may carry several tags (e.g. `[staff-console, service-requests]`), but never put one question on every
  page: identical text everywhere is duplicate content for search engines.
- A feature page can pull extra tags with `faq_tags: [polls]` in its front matter.
- Rendering: `_includes/faq.html` (`want="home" grouped=true theme="dark"` on the homepage, `want=page.slug
  theme="light"` in `_layouts/feature.html`). The first question is open (one per group on the homepage).

## Writing rules

Follow the repo `CLAUDE.md` (Marketing Copy Rules, Natural writing, rioplatense Spanish, technical-terms table,
forbidden names), with the FAQ exception:

- Answers may state **what** Mirigi can do: capabilities, limits, channels, who sees what, direct yes/no answers.
- Never **how**: configuration steps, setting names, rule combinations, step-by-step workflows, internal conveniences.
- Verify every claim in the product code (`/home/fede/repos/mirigi/src/mirigi-backend`, `mirigi-frontend`,
  `mirigi-staff`) before publishing; drop what you cannot ground.
- Write real buyer questions (board, property manager, resident) and answer them directly in 2 or 3 sentences.
- Each feature page should have one answer that opens with a one-sentence definition of the feature ("Amenity
  reservations in Mirigi are ..."): AI assistants quote those definitions.
- No unproven superlatives ("the first", "the only"), no dash-delimited asides, no filler.
- Do not repeat a homepage question on a feature page with different wording; tag the existing item instead.
- Keep YAML valid: quote any text that contains a colon, quotes or `#`, and run the check script after editing.
