# أصول للاستثمار العقاري — Osoul Real Estate Investment

Portfolio demo: a marketing site for a fictional real estate investment company in
New Cairo. Arabic (RTL) is the primary site; `/en/` is a single English summary page.

Every name, project, price, figure and return on this site is an example. The company
does not exist, the phone number and address are placeholders, and no form sends
anything: the enquiry form composes a WhatsApp message on the visitor's own device.

## Page map

| Page | Path | Content |
| --- | --- | --- |
| Home | `/` | Positioning, three investment models, three projects, decision criteria, five-step process, illustrative numbers |
| About | `/about/` | Company history, four investment criteria, governance, partners |
| Models | `/invest/` | Development fund, direct unit investment, managed rental portfolio: minimums, term, fees, fit, comparison table, worked examples, risk disclosure |
| Projects | `/projects/` | Comparison table and three project profiles |
| Project | `/projects/<slug>/` | Ruba, Mirsat, Murabba: key facts, build progress, unit table, payment plan, amenities, investment case, risks |
| Process | `/process/` | Five steps with durations and outputs, documents received before signing, what the company does not do |
| Team | `/team/` | Four roles with example names, decision structure |
| FAQ | `/faq/` | Twelve questions including whether returns are guaranteed |
| Contact | `/contact/` | Enquiry form that builds a ready WhatsApp message, office details |
| English | `/en/` | One-page summary for non-Arabic buyers |
| Not found | `/404.html` | Styled 404 with the shared header and the way back |

## Built, not hand-edited

`python3 _build/build.py` generates every page from `_build/data_projects.py` and
`_build/data_invest.py`, plus the shared header, footer, navigation, breadcrumbs,
metadata, `sitemap.xml` and `robots.txt`. `_build/crawl.py` checks every internal link
and asset; `_build/measure.py <path>` reports the bytes a phone loads for a page.

`config.verify()` fails the build if any page ships a `tel:` link, a `wa.me` link or a
form with an action or method, so the demo cannot accidentally turn into a live
enquiry route.

## Craft notes

- One visual idea: institutional. Navy ink, limestone paper, a single brass rule.
  Alexandria for display, IBM Plex Sans Arabic for body, tabular numerals in every
  figure so columns do not shift.
- Structure is editorial rather than card-based: hairline rules, wide margins,
  alternating image and text rows, and a dark band for decision criteria.
- Mobile first where it matters: stacked data tables that keep their labels, a fixed
  action bar, and a project hero that becomes an image above a text panel.
- Motion is limited to a short reveal on transform and opacity, counters that settle
  on their exact printed value, and a progress bar that fills once. All of it is off
  under `prefers-reduced-motion`.
- Checked at 390 and 1280 wide, keyboard focus is visible, and the heaviest page
  loads about 200 KB of images on a phone.

## Photography

Stock photographs from Pexels, free to use under the
[Pexels licence](https://www.pexels.com/license/), cropped and compressed into the
repository. They illustrate the fictional projects and are not photographs of real
Osoul projects. Pexels photo IDs: 36355687, 33414224, 34991807, 30816308, 38478529,
23314700, 19899070, 33643675, 18267934, 36777853, 19227245, 7018387, 35395078,
30617023, 13227045, 34464171, 34823930, 17382269, 5673481, 7098061.
