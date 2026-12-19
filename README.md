# Art Moves

A free weekly brief on notable auction sales in art and luxury: who bought, what they paid, and what the sale says about how wealthy families hold capital. Live at https://art-moves.pages.dev/.

It is written for readers who know finance and are new to the art market.

How it is made: Perplexity researches the week's sales into a separate public research repo, [`ryanbwatt/art-moves-research`](https://github.com/ryanbwatt/art-moves-research). Claude checks those leads against pages it opens itself, adds rows and drafts the issue. `scripts/validate.py` checks every row, and the weekly run merges its own issue pull request only when validation and the other checks pass (see Weekly run below). I set the rules, the sources and the checks; every other change is merged by me.

Figures are reported as the cited sources published them. They are not guaranteed to be accurate.

| Path | What it is |
|---|---|
| `src/data/sales.json` | One object per sale. The source of truth |
| `src/issues/NNN.md` | Issue text. `{{sale:ID}}` renders a sale, `{{table}}` renders the issue's table |
| `src/pages/about.md` | Method page |
| `src/assets/` | Stylesheet and images. Images may be found through web search; each records its credit and source page on the sale, and none are taken from sothebys.com. `image.kind` is `photo` or `illustration`; an illustration is AI-generated, used only when no photo of the lot can be found, and its credit must say so |
| `scripts/fx.py` | Fills USD conversions from ECB reference rates |
| `scripts/validate.py` | Checks every row; must pass before a pull request |
| `scripts/test_validate.py` | Tests that `validate.py` rejects known-bad rows. Run `python3 scripts/test_validate.py` |
| `src/config.json` | Site address, the sign-up form's target, and the email footer (`email.unsubscribe` is the link the email service fills in; `email.postal_address` must be set before sending to a list). The sign-up form shows only while `subscribe.action` is filled in; it posts to Buttondown |
| `scripts/build.py` | Renders everything into `site/` |
| `scripts/newsletter.py` | Drafts the Sunday email for an issue into `email/` as HTML and plain text. Drafts only; the editor sends |
| `email/` | Email drafts. Not published |
| `site/` | The published site. Generated; do not edit by hand |
| `functions/`, `analytics/` | Visit logging. Not part of the build; see Visit logging below |
| `docs/PRINCIPLES.md` | Guiding principles: the question each issue answers, read-through to peer artists, verdicts, reader questions. Includes a proposed build that is not started |
| `docs/PRESSURE_TEST.md` | Audit of the project and the open questions for the editor |
| `ACCURACY.md` | Re-check of Issue 1 against its sources, and what the auction houses' sites allow |
| `BUILD_LOG.md` | Running record of the build |
| `WEEKLY_RUN.md` | Instructions of the retired Perplexity automation (Issues 2 and 3). Kept for the record |

Run, in order: `python3 scripts/fx.py`, `python3 scripts/validate.py`, `python3 scripts/build.py`, `python3 scripts/newsletter.py`. Python 3, no packages.

## Hosting

Cloudflare Pages, project `art-moves`. `.github/workflows/deploy.yml` uploads `site/` on every merge to `main` that changes it. It needs one repository secret, `CLOUDFLARE_API_TOKEN`: a Cloudflare API token with the single permission Account > Cloudflare Pages > Edit.

## Visit logging

Page views are counted on the server, not in the page. `functions/_middleware.js` serves each page untouched, then writes one row to a Cloudflare D1 database: the page, the referring site, city and country, device type, and the network the reader is on. No script or cookie is added to the pages, and no IP address is stored.

The database is shared with ryanwatt.ca, and the report is at `ryanwatt.ca/admin` with a site filter. `analytics/log.js` is an identical copy of the file in the `ryanbwatt/ryanbwatt.com` repository, where its tests live; change both together. It needs the D1 database `ryanbwatt-visits` bound to this Pages project as `DB`, Production only. Without the binding the site behaves as before and logs nothing.

A link ending in `?via=name`, such as `art-moves.pages.dev/002?via=email`, is recorded under that name. `src/assets/_routes.json` keeps images, the stylesheet and the data files from invoking the function.

## Weekly run

Two scheduled tasks, since Issue 4:

| When (Sundays, Eastern) | Task | What it does |
|---|---|---|
| About 7:00 AM | Perplexity | Researches the week's sales and commits `research/YYYY-MM-DD.json`, then an empty `research/YYYY-MM-DD.done`, to `ryanbwatt/art-moves-research` |
| 8:37 AM | Claude | Reads that file, re-checks each lead against pages it opens itself, adds rows, drafts the issue, runs the four scripts, opens a pull request from `issue/NNN`, and merges it when validation and the other checks pass |

Neither task sends the email. The saved scheduled tasks are what run; this section describes them.

`WEEKLY_RUN.md` is the instruction set of the earlier Perplexity automation that researched, drafted and merged Issues 2 and 3 on its own. It is retired and kept for the record; its sourcing, buyer, image and voice rules still describe how an issue is made.

## Publishing rule

Changes go on a branch and a pull request. Nothing is pushed to `main` directly. The weekly run may merge its own issue pull request (editor's decision, 15 Nov 2026); every other pull request is merged by the editor.
