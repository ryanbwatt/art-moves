# Art Moves Build Log

Kept in this repo. Sessions 1 to 3 were written before the repo existed and were moved in at Session 4.

## Session 1: Wed Nov 11, 2026. Planning

### What Ryan asked for
A build architecture proposal for Art Moves, with no code, repo writes, deployment, or automation until he approves in writing.

### What Computer did
| Step | Capability used | Result |
|---|---|---|
| Read the project brief | File reading | Brief parsed; planning-only constraints noted |
| Site discovery | Code execution (HTTP requests, DNS lookups) | ryanbwatt.com identified as static HTML on Cloudflare Pages, project `ryanbwatt-com` |
| GitHub check | Public GitHub pages only | One public repo (`peaked-redesign`), unrelated to the site |
| Connector check | Connector discovery | GitHub, Vercel, and Cloudflare connectors exist but are not connected; GitHub connection prompt shown |
| Source feasibility test | Page fetching with extraction | Christie's readable; Phillips partly; Sotheby's failed |
| Market research | Web search | Confirmed material for Issue #1 and the New York marquee week dates |
| FX source test | Code execution | ECB reference rates via the Frankfurter API returned rates for a past date |
| Proposal | Document writing | `art-moves-architecture-proposal.md` |

Model: Claude Fable 5.2 as orchestrator. No sub-agents.

### Decisions and reasoning
| Decision | Reason |
|---|---|
| Recommend `/art-moves` over a subdomain | No DNS change, one repo, inherits the site's design |
| JSON file in Git over a database | A few dozen rows a week; Git gives history and portability |
| Research at run time over coded collectors | Two of three house sites were unreliable to automated reading |
| Per-category thresholds | One number does not work across paintings, watches, and handbags |
| Replace "how it was funded" with guarantee tracking | Buyer financing is rarely public; guarantees are published |
| Pull request as the approval gate | Gives a diff, a preview, and a single action to publish |

### What worked well
- Identifying the host without any account access: the `pages.dev` address serves a byte-identical copy of the site.
- Parallel research: ten searches and page reads at once surfaced enough verified material to outline Issue #1.
- Reading the auction calendar exposed a scheduling point the brief did not anticipate: New York marquee week falls after Issue #1.

### Limitations, failures, and workarounds
| Issue | What happened | Workaround |
|---|---|---|
| GitHub not connected | Could not look at private repos, so the site repo is unconfirmed | Connection prompt shown; public profile checked meanwhile |
| GitHub public API rate limit | The unauthenticated API refused the request from the shared sandbox address | Read the public profile page instead |
| DNS tooling | `dig` and `whois` are not installed in the sandbox, and the DNS-over-HTTPS lookups for NS and TXT returned nothing usable | Inferred Cloudflare from A records and headers; nameservers unconfirmed |
| Sotheby's pages | Sale page and press page both failed to load | Search results still surfaced Sotheby's pages; plan relies on press fallback with a source flag |
| Phillips index pages | Past-auctions and press index returned no listings | Individual auction pages do show lot prices; reach them via search |
| Credit estimate | The brief asks for a per-run estimate; Computer cannot predict its own credit use reliably | Measure it from the Phase 4 test run |

### Cost
Time: one planning session. Credits: check the usage page for this session; not estimated here.

## Session 2: Wed Nov 11, 2026. Phase 1 scaffold

### What Ryan asked for
"Go": approval of the architecture proposal with all defaults.

### What Computer did
| Step | Capability used | Result |
|---|---|---|
| Checked GitHub access | Connector discovery | Still not connected; connection prompt shown again |
| Read the live site's stylesheet and page markup | Code execution | Art Moves pages reuse the site's nav markup and `/style.css` unchanged |
| Wrote the data layer | Code execution | `sales.json` schema, `fx.py` (ECB rates), `validate.py` |
| Wrote the page builder | Code execution | `build.py`, standard library only: landing, issue, archive, data, method pages plus CSV and JSON downloads |
| Two sample rows | Earlier research | One Christie's painting, one Phillips watch, both from house pages |
| Visual check | Headless browser (Playwright) | Five pages rendered at 1280px and 375px; no horizontal overflow; column sort works |

### Decisions and reasoning
| Decision | Reason |
|---|---|
| Build locally before the repo is known | The scaffold does not depend on the repo; it keeps the timeline moving while GitHub is unconnected |
| Source in `art-moves-src/`, output in `art-moves/` | Output is committed so the host needs no build step; the two folders drop into any repo |
| No Markdown library | A 30-line renderer covers what issues need and keeps the build dependency-free |
| Did not create a Computer preview link | The brief says publish nothing without approval; screenshots are enough for layout review |
| Sample issue numbered 0 and flagged | It must be removed before Issue #1 and cannot be mistaken for editorial |

### What worked well
- The FX script, validator and builder ran clean on the first full pass.
- Matching an existing hand-written site was simple because its CSS is small and documented in comments.

### Limitations, failures, and workarounds
| Issue | What happened | Workaround |
|---|---|---|
| GitHub still not connected | No repo access, so no branch, PR or Cloudflare preview URL | Work is committed in a local repository in the Computer workspace, ready to push |
| No real preview URL | Without the repo there is no Cloudflare branch preview | Local server plus screenshots |
| First CSS pass | The site's `#content a` rule outranked the Art Moves brand-link colour | Raised selector specificity; caught in the screenshot review |

### Cost
Time: one short session. Credits: see the usage page.

## Session 3: Wed Nov 11, 2026. GitHub connected, repo found

### What Computer did
| Step | Capability used | Result |
|---|---|---|
| Connected GitHub | GitHub connector (second attempt; the first authorization failed) | Read access to private repos |
| Found the site repo | GitHub CLI, read-only | `ryanbwatt/ryanbwatt.com`, private, Astro 7, Cloudflare Pages building from `main` |
| Read the repo's working rules | File reading | `AGENTS.md` and `DECISIONS.md` set strict design rules the Phase 1 scaffold does not follow |
| Found earlier Art Moves work | Git history | Unmerged branch `worktree-art-moves` (Nov 8): Astro routes, RSS, a pilot Issue #1, a different issue format |

### Decisions and reasoning
| Decision | Reason |
|---|---|
| Stopped before opening any pull request | The scaffold overlaps and conflicts with the existing branch; which one wins is Ryan's call |

### What worked well
- Reading the repo's own rule files before writing to it caught the conflict before anything was pushed.

### Limitations, failures, and workarounds
| Issue | What happened | Workaround |
|---|---|---|
| Wrong stack guess in the proposal | From outside, the site looked like plain HTML with a small template script. It is Astro. The host and deploy path were right | Corrected here; the scaffold's static output would still deploy, but it is not how the repo adds pages |
| Scaffold built without repo context | Phase 1 was built while GitHub was unconnected, so it missed the site rules (no page heading, no hairline rules, no JavaScript, 500px column) and the existing branch | Keep the data layer; rework the pages once Ryan picks a path |
| Brief did not mention the earlier build | The Computer brief said "you have no other context" | Surfaced the branch and asked |

## Session 4: Wed Nov 11, 2026. Direction change: standalone site

### What Ryan asked for
A thought partner on where Art Moves should live, then: its own repo and URL (following how Patrick Collison links ventures out to their own domains), his name off the site, public images of the works, and a design inspired by David Zwirner, Gagosian, Hauser & Wirth, 52 Walker, Platform, Uprise Art, Artsy, and the architecture firms OMA, KPF and Herzog & de Meuron.

### What Computer did
| Step | Capability used | Result |
|---|---|---|
| Checked how patrickcollison.com handles projects | Page fetch and code execution | Writing stays on his site; ventures link out to their own domains |
| Looked at the reference sites | Headless browser screenshots | Zwirner, Gagosian, OMA and 52 Walker loaded; Artsy and Herzog & de Meuron returned bot checks |
| Found a usable image | Wikimedia Commons API | Public-domain photograph of the Kandinsky, with credit recorded in the data |
| Redesigned the site | Code execution | Standalone pages: white ground, image on a pale wall, serif headlines, label column, index table |
| Visual check | Headless browser | Five pages at 1440px and 375px, no overflow, no console errors, sort works |
| New repo | GitHub CLI | Private `ryanbwatt/art-moves`, scaffold on a branch with a pull request |

### Decisions and reasoning
| Decision | Reason |
|---|---|
| Separate repo and URL | Matches the Collison pattern, keeps the personal site's rules intact, allows images, and can take a custom domain later |
| Left the old `worktree-art-moves` branch alone | It no longer conflicts, and its pilot issue exists nowhere else |
| Read "public images" as public domain or openly licensed | The brief's copyright rule excludes auction-house photographs |
| Relative links and committed output | The site works at any address and needs no build step on the host |
| Editor unnamed; gallery disclosure kept generic | Ryan wants his name off a standalone site |

### What worked well
- The data layer and builder from Phase 1 carried over; only templates and CSS were rewritten.
- The image field is validated like any other fact: no licence and source, no image.

### Limitations, failures, and workarounds
| Issue | What happened | Workaround |
|---|---|---|
| Phase 1 pages thrown away | They were built to match ryanbwatt.com before the direction changed | Kept scripts and data, rewrote presentation |
| artmoves.com | Registered by someone else since 2003 | Launch on the host's free address; pick an available domain later |
| Two reference sites blocked automated viewing | Artsy and Herzog & de Meuron served bot checks | Worked from the four that loaded and general knowledge of the other two |
| Font request | Asking Fontshare for both families in one URL silently returned only one, so headlines fell back to Times | Split into two requests; caught in the screenshot review |
| Images are scarce | Most contemporary works and all watches, cars and jewelry have no free image | Sales without one show a plain category tile |
| Cloudflare not connected | Computer cannot create the hosting project | Ryan creates it, or connects Cloudflare |

## Session 5: launch, personal-site link, Phase 2 research (11 Nov 2026)

**Asked:** merge the scaffold, host on free Cloudflare, add a Projects link on ryanbwatt.com, bring contact details onto its About page, start the research.

**Done**

| Step | Result |
|---|---|
| Merged PR #1 (scaffold) and PR #2 (deploy workflow) on `art-moves` | On Ryan's explicit instruction each time. Default stays: he merges. |
| Hosting | Cloudflare Pages project `art-moves`, deployed by a GitHub Actions workflow on merges to `main` that touch `site/`. Live at art-moves.pages.dev. No DNS changed. |
| ryanbwatt.com | PR #3: new Projects page (last in nav) with Art Moves and a one-sentence description; contact details added to About. Contact page left in place. Not merged. |
| Phase 2 research | 34 sale rows, 12 Oct to 11 Nov 2026, in `src/data/sales.json`. Draft PR on branch `issue/001`. |

**Capabilities used:** web search and page fetching, structured extraction from fetched pages run in parallel, GitHub CLI, Python scripts in a cloud sandbox, headless browser screenshots. Connectors: GitHub. Model: Claude (orchestrator); a smaller model for page extraction.

**Research method**

1. About 45 pages fetched: house press releases and results pages first, then trade press (The Art Newspaper, Artnet, Apollo, Observer, Reuters, Hodinkee, Rapaport, WatchPro).
2. Each page reduced to structured lot records (529 lot mentions), then deduplicated by hand into 34 rows.
3. Every figure in a row comes from a fetched page. Where sources disagreed, the row says so in its notes.
4. USD conversion by script, ECB reference rate on the sale date.
5. `validate.py` passes on all 34 rows.

**Decisions**

- Kept only rows above the thresholds. Dropped the two sample rows and the sample issue.
- Popova buyer: two outlets report different things (an advisory firm; a Christie's executive taking the bid). Row is marked anonymous with both reports in the notes.
- One reported buyer only: Shawn Mehta, on a Journe watch, attributed to Hodinkee, including his statement that he bid for a friend.
- Removed a Lalanne design row because the source did not say which Lalanne made the work.
- Issue table now shows the estimate range only; long notes stay on the sale card and in the CSV.

**What worked well**

- Parallel fetch plus extraction turned 45 pages into comparable records in a few minutes.
- Cross-checking press against house releases caught real errors: a hammer price reported as the final price (Journe Régence, CHF 7.1m vs 8.68m), and two different totals for one watch set.
- The validator caught nothing wrong, but it forced every row to carry sources, a price basis and an estimate comparison.

**Limitations, failures, and workarounds**

- Cloudflare: the connector had no Pages actions; the dashboard's Git connection looped (Cloudflare changed its GitHub flow on 10 Nov); the Global API Key was the wrong credential type. Workaround: deploy from GitHub Actions with a Pages-only token stored as a repo secret. First run failed until the secret existed.
- No 1Password connector exists, and the desktop view was not available from a phone, so Ryan had to add the secret himself.
- Sotheby's auction pages do not expose sold prices to a fetch. All 9 Sotheby's rows rely on press, so none is better than medium confidence.
- Christie's and Phillips press releases do not say on the page whether lot prices include premium. Confirmed indirectly (Christie's results pages state totals include premium; hammer prices reported by press are lower by the expected margin).
- Extraction hit a concurrency cap of 16 parallel calls; reran the remainder in a pool of 6.
- Gaps: no fashion or handbag result in the window with a readable price (Christie's Paris handbag sale closes 13 Nov). Design is one low-confidence row. Jewelry is one row; Sotheby's Geneva jewels sold on 11 Nov and had no results yet. No Hong Kong sales fell in the window.
- Images: only the Kandinsky has a verified public-domain image. Others need title-level matching on Wikimedia Commons before use.
- Several sale dates (Phillips watch sessions, Christie's Paris evening sale, Al Thani session) are not confirmed to the day.
- Link checker reports 10 warnings: sites that block scripted requests. The pages were read during research.

**Cost:** credit use not measured per step; check the usage page for this task. Elapsed research time roughly 40 minutes.

## Session 6: buyer rule and Issue 1 draft (11 Nov 2026)

**Asked:** always name the buyer and link, in a new tab, to a profile showing who they are and how they made their money. Merge the personal-site PR.

**Done**

| Step | Result |
|---|---|
| ryanbwatt.com PR #3 | Merged on Ryan's instruction. |
| Buyer rule | New field `buyer_profile_url`. Named buyers link out in a new tab on sale cards, the issue table and the home list. Validator warns when a named buyer has no profile link. Method page updated. |
| Popova row | Changed from anonymous to reported: Beaumont Nathan, credited to Apollo citing the Baer Faxt. |
| Issue 1 | Written in `src/issues/001.md`: top line, seven featured sales, who bought, market signal, outside fine art, how to read the numbers, full table. |

**Decisions**

- "Name the buyer" is applied to every buyer a credible outlet has reported. No further names were found for the other 32 lots after a targeted search, so they stay anonymous with what is on the record about the bidding.
- The two named parties are an adviser and a boutique head, each likely acting for someone else. Their profile links explain their role, not a fortune. The rule fits better once a principal is named.

**What worked well:** re-reading my own draft against the data caught a wrong claim (that the Kandinsky hammered near its low estimate; it hammered above the high) before it shipped.

**Limitations:** every statement in the issue traces to a fetched page, but press sources were read through summaries, not line by line. Ryan should spot-check the seven featured sales before merging.

## Session 7: deploy fix, Project setup, Sunday automation (11 Nov 2026)

Two Computer threads worked this session. The build thread fixed the personal-site deploy. A second thread set up the Project and the automation, and wrote this entry from the build thread's transcript and the repo.

**Asked**

- Build thread: "status? how come projects not showing on ryanbwatt.com?", then "just added ryanbwatt.com", then "merge".
- Second thread: a pasted context pack to turn into a Project; "what do you recommend? when should I use a project?"; "go"; "yes"; then "do all 3 of the suggested", read as the three items the build thread had left open: the Sunday automation, this log entry, and the one-paragraph explanation of Computer.

**Done**

| Step | Result |
|---|---|
| Issue 1 | Art Moves PR #3 merged by Ryan. The deploy workflow ran and Issue 1 is live at art-moves.pages.dev. |
| Personal-site deploy fix | ryanbwatt.com PR #3 was merged but Cloudflare never built it. Ryan restored the Cloudflare GitHub app's access to the repo. PR #4, a one-paragraph README note, gave Cloudflare a new commit to build, and was merged on Ryan's instruction. The Projects page and the About contact details are live. |
| Project | Created as "Ryan HQ", since renamed "Art Moves". Ryan's context pack is the Project instructions. The build thread was moved in, and a snapshot of this log and the architecture proposal sit in Project files. Section 4 of the instructions was rewritten to match the build as it stands. |
| Sunday automation | "Art Moves weekly issue draft". Sundays 9:00 AM ET, first run 15 Nov 2026. Fresh session each run, inside the Project, Standard mode. It opens a pull request and has no merge step. Its saved instructions are copied to `WEEKLY_RUN.md`. |
| Explanation of Computer | One paragraph, at the end of this file. |

**Capabilities used:** GitHub CLI, page fetching, Projects (instructions, files, moving a thread), memory search across threads, reading another thread's transcript, scheduled automation. Second thread's model: Claude Fable 5.2 as orchestrator, no sub-agents.

**Computer on its own vs. Ryan**

| Computer on its own | Ryan |
|---|---|
| Diagnosed the missing build from the absent Cloudflare check on the merge commit, without Cloudflare access | Restored the Cloudflare app's repo access in GitHub; Computer could neither see nor change that setting |
| From a new thread, found the build thread, its documents and its three open items without being given links | Said "merge" for each merge |
| Checked for an existing Project and an existing automation before creating either | Approved moving the build thread into the Project, which Computer could not undo |
| Wrote the automation's instructions from the approved proposal, the repo's scripts and the failures recorded in this log | Approved the rewrite of the Project instructions |

**Decisions**

| Decision | Reason |
|---|---|
| Fresh session per run, all state in the repo | As proposed. A run must not depend on what an earlier chat happened to remember |
| The window starts where the last merged issue ended | Issue 1 ran to 11 Nov, so a fixed Sunday-to-Saturday week would cover 8 to 11 Nov twice. It also survives a skipped week |
| Full instructions saved in the automation, with a copy in the repo | The run works even if the repo copy is missing. The copy keeps a record under version control. The saved automation is what runs |
| No test run tonight | Issue 1 covers through today, so there is nothing new to collect. The 15 Nov run is the test |
| One-off 18 Nov run for marquee week not created | It was a default in the proposal but not one of the three items asked for. Flagged to Ryan |
| This entry arrives as a pull request | The publishing rule: nothing is pushed to `main` |

**What worked well**

- One thread picked up another's open items: memory search found the build thread, its transcript gave the three items.
- Checking state before acting. By the time "do all 3" arrived, the Projects link was already live, so nothing was redone.
- A missing build check on one commit was enough to diagnose the deploy failure from outside Cloudflare.

**Limitations, failures, and workarounds**

| Issue | What happened | Workaround |
|---|---|---|
| Cloudflare did not build the merge | Probably caused by Session 5: while connecting Art Moves in Cloudflare, the Cloudflare GitHub app's repository access was narrowed to `art-moves`. Cause not confirmed, but restoring access fixed it | Ryan restored access |
| Restored access does not rebuild an old commit | Cloudflare only builds on a new commit | A small README pull request |
| Ambiguous instruction | "Do all 3 of the suggested" did not say which three | Read the build thread's last message, which listed exactly three; stated the assumption in the reply |
| Two threads, one log | The second thread cannot write to the build thread's workspace, and the build thread's checkout is now behind `main` | This pull request; the build thread should pull before its next change |
| Project renamed mid-session | The Project's title changed while the second thread was saving files. The file path changed with it and a save failed | Re-synced under the new name and saved again |
| Project instructions out of date | The context pack still described a page on ryanbwatt.com in its planning phase | Flagged, then rewritten on approval |
| Thread move is one-way | Computer can move a thread into another Project but not back to no Project | Asked first |
| Automation untested | No run has happened yet | First run is the test; fix on 15 Nov if needed |
| `status: draft` | The builder ignores `status` unless it is `sample`, so merged Issue 1 still says draft in its source | Cosmetic; left as is |
| Method page ahead of the build | It said a Sunday run existed before one did | True as of this session |

**Would land with an enterprise buyer**

- Approval gates hold when no one is watching: the scheduled run can open a pull request and cannot merge one.
- Standing instructions: a team writes its rules once in a Project and every session there starts with them.
- It asked before the one step it could not undo, and did not ask before the steps it could.
- It said what it could not see (a hosting setting) and handed the person the exact place to fix it.

**Cost:** credit use not measured; check the usage page for both threads.

## Session 8: guiding principles from the editor (13 Nov 2026)

**Asked:** in what reads as a dictated note, after a conversation with his mother, Ryan added principles for the product. Paraphrased prompt: when someone like Ken Griffin buys a $100M Rembrandt, say what it means for Rembrandt and, more to the point, for similar artists, the way AMD moves when Nvidia does; explain why prices move; say whether a peer is now a buy and how to buy it. Add a set of questions on the site (budget, timing, painting or photograph or sculpture) that tailor it for readers who know nothing about art. Through all of it keep answering one question: why do people who are careful with money buy art at all?

**Done**

| Step | Result |
|---|---|
| Read current state first | This log, the open PR #4, `WEEKLY_RUN.md`, the data schema and the Project's notes from the earlier product discussion |
| Checked the premise against research | Five searches: art returns, collector motives, price spillover between artists, current buyer's premium rates, and Rembrandt's circle. Sources are linked in `PRINCIPLES.md` |
| Wrote `PRINCIPLES.md` | The thesis, read-through rules, verdict form, reader questions, guardrails, and a proposed build |
| Did not build | Ryan's rule is architecture first. The read-through data, the questions page and the weekly-run changes wait for his approval |

**Capabilities used:** Project memory, GitHub CLI, web search, file writing. Model: Claude Fable 5.2 as orchestrator, no sub-agents.

**Computer on its own vs. Ryan**

| Computer on its own | Ryan |
|---|---|
| Treated a loose dictated note as a brief and separated it into three ideas: read-through, reader questions, thesis | Supplied the ideas and the analogy |
| Tested the stock analogy against published research instead of accepting it, and wrote down where it breaks | To decide: verdict wording, whether routes include gallery works, whether to prototype before 18 Nov |
| Noticed two conflicts with existing rules and wrote guardrails for them (below) | |
| Left the Sunday automation alone so its first run on 15 Nov tests one thing | |

**Decisions**

| Decision | Reason |
|---|---|
| Principles go in the repo as their own file | The weekly run starts fresh each time and reads the repo. A principle that lives only in a chat is lost |
| Read-through is keyed to the sale, not the buyer | Only 2 of 34 Issue 1 buyers were named, and both were intermediaries. A feature that needs a named billionaire would rarely fire |
| Verdicts proposed as Worth a look, Wait or Pass, with no price targets | The About page says nothing on the site is investment advice. An opinion with its basis shown fits that; a predicted return does not |
| Routes over listings | A route (this artist's etchings sell for this range at these sales) stays true for months. A single lot is gone in a week |
| Reader answers stay in the browser | No account, no tracking and no new service, so nothing needs approval. The cost: no record of what readers choose |
| Corrected the example | Bruegel is not in Rembrandt's circle, as Ryan said himself. The file uses Lievens, Dou, Flinck and Bol so the example is not copied into an issue by mistake |

**Limitations, failures, and workarounds**

| Issue | What happened | Workaround |
|---|---|---|
| The analogy is weaker than it sounds | The one study found on peer prices puts the effect at 2 to 3% for a 10% move in peers, and it is a single working paper on abstract artists | Read-throughs carry a signal label (observed, pattern, none yet) and the issue checks peers' actual results |
| The honest answer to the thesis may be unwelcome | After correcting for which paintings get resold, broad art returns are 6.3% a year with a Sharpe ratio of 0.11, and the buyer pays 28% on top of the hammer price | The thesis is framed as use, identity and access first, with holding value as a constraint. Said plainly in the file |
| Motives conflict with the buyer rule | "Why they bought" invites guessing about private people | Motives are printed only when reported or stated; otherwise the issue reads the structure of the sale |
| Suggesting things to buy raises the stakes on the gallery disclosure | The editor works with a gallery | Any gallery work suggested would be labelled; auction-only is the proposed default |
| Open PR #4 touches this file | A second branch from `main` would conflict | This branch is stacked on `log/session-7`. Merge #4 first, or merge this one and close #4 |
| Dictation | Names came through as "Broegel" and "Maddie" | Read as Bruegel and Matt from context |

**Would land with an enterprise buyer**

- It took a spoken, unstructured idea and returned a structured proposal with sources, without being asked to check the premise.
- It disagreed with part of the brief, showed the evidence and still delivered what was asked.
- It found where a new request collided with rules written in earlier sessions and resolved the conflict in writing.
- It stopped at the approval line the team had set: a proposal and a pull request, no build.

**Cost:** credit use not measured; check the usage page for this thread.

## Session 9: merges and a pressure test (14 Nov 2026)

**Asked:** merge PRs #4 and #5. Then look across this thread and the other thread in the Project, and come back with questions that harden the project against critics now and after. Use Tom Bilyeu's public Instagram captions on validating a business with AI as the model. Stated goal: get young and middle-aged men engaged in art; the payoff is not meant to be money.

**Done**

| Step | Result |
|---|---|
| Merged PR #4, then PR #5 | On Ryan's instruction. Neither touched `site/`, so nothing was redeployed |
| Read the other thread | The build thread, 28 exchanges, including the product discussion of 12 Nov (way-in pyramid, guess-the-price card, picks) |
| Read Bilyeu's posts | One Instagram caption and his profile fetched in full; three more captions read as search excerpts. Quoted and linked in `PRESSURE_TEST.md` |
| Ran his tests on Art Moves | Three searches (competing newsletters, beginner collectors, arts attendance by sex) plus the repo's own data |
| Wrote `PRESSURE_TEST.md` | Audit, the attacks to expect, 14 questions with a lean on each |

**Capabilities used:** GitHub CLI, memory search and reading another thread's transcript, web search, page fetching (a public Instagram caption was readable without a login), file writing. Model: Claude Fable 5.2 as orchestrator, no sub-agents.

**Computer on its own vs. Ryan**

| Computer on its own | Ryan |
|---|---|
| Found and read the other thread without a link | Said "merge" for both PRs |
| Turned a creator's sales-flavoured posts into five tests and adapted "will 1,000 people pay $100" for a project with no revenue goal | Chose the framework |
| Audited its own earlier work and reversed its own recommendation from Session 8 | To answer: the 14 questions |

**Decisions**

| Decision | Reason |
|---|---|
| Call: change it, do not kill it | Six features proposed across two sessions, no confirmed reader, no way to count one |
| Recommend a feature freeze for now | Session 8 recommended prototyping the read-through. Under these tests, a reader's reaction and a first scheduled run are worth more than a seventh feature |
| Questions carry a lean | The same format got a full set of answers on 12 Nov |

**Limitations, failures, and workarounds**

| Issue | What happened | Workaround |
|---|---|---|
| Thread list | Asking for the Project's threads returned every personal thread | Picked the build thread by title and content |
| Dictation | "Arvise" and "Tom Billia" | Read as Art Moves and Tom Bilyeu |
| Premise check | The stated gap in men's interest is 16% against 20% for museum and gallery visits; the larger barrier in the survey is time | Recorded in the audit; question 1 asks what stops Matt |
| Competitor scan | Not exhaustive; four searches | Labelled as such |
| No reader data | The site has no sign-up or visit counts, so nothing about real use could be checked | Questions 5 to 7 |

**Would land with an enterprise buyer**

- It was asked to attack its own work and did, down to withdrawing advice it gave the day before.
- It carried context across two threads without being handed either one.
- It checked the sponsor's premise against public data before building on it.

**Cost:** credit use not measured; check the usage page for this thread.

## Session 10: answers, a sign-up, the Sunday email, and a re-check (14 Nov 2026)

**Asked:** the editor answered the 14 pressure-test questions in one dictated reply and said to merge PR #6. Then: add a sign-up to the site; he will send an email each Sunday, headline first and easy to digest, in the manner of the Wall Street Journal editor's daily note; use the auction houses' own databases more; and be more aggressive with images, since they are public on the internet. He had not done the spot check of Issue 1.

**Done**

| Step | Result |
|---|---|
| Recorded the answers | Added to `PRESSURE_TEST.md` in general terms, then merged PR #6 on the editor's instruction. Docs only, so nothing was redeployed |
| Sign-up section | Built into the home page and each issue page. It is a plain HTML form with no script, pointed at whichever email service is named in `src/config.json`. It renders nothing until that line is filled in, so this change can merge before a service is chosen |
| Sunday email | `scripts/newsletter.py` drafts `email/NNN.html` and `.txt` from the issue's front matter and the data: headline as subject, a "Plus" line, five short numbered sections, a link to the full issue. Issue 1 comes to 527 words, about two minutes. A plain-text copy was placed in the editor's own drafts folder, addressed to himself. Nothing was sent |
| Re-check of Issue 1 | All seven featured prices match their sources. Two statements in the text were wrong and nine rows contradicted their own notes. Corrected, dated and listed on the issue. See `ACCURACY.md` |
| Auction-house data | Read the houses' terms. No public feed; two of three forbid automated collection. Wrote up the route that holds: press offices, one page at a time, and a licensed database if wanted |
| Image question | Answered in the reply, not built. The published rule stands until a replacement is agreed |

**Capabilities used:** GitHub CLI, web search and page fetching (house terms, lot pages, pricing pages for four email services), code execution, a headless browser for checks at desktop and phone widths, the connected email account for one draft, memory. Model: Claude Fable 5.2 as orchestrator, no sub-agents.

**Computer on its own vs. Ryan**

| Computer on its own | Ryan |
|---|---|
| Noticed the repo had been made public since the last session and kept private names and commercial terms out of everything committed | Said "merge" for PR #6 |
| Checked the connected email-marketing account before using it, found it belongs to another organisation the editor works with, and did not use it | To decide: which email service. That is a new service, so it waits for his approval |
| Re-read its own Issue 1 against the sources and published corrections to its own work | Still owes his own read of the seven sales |
| Declined to act on "public images are free to use" and came back with three routes that are | To decide: the image rule |
| Added a validator rule so the guarantee error cannot recur silently | |

**Decisions**

| Decision | Reason |
|---|---|
| Form is switched off by configuration, not by leaving it out | The page work is done and reviewed once; turning it on is a one-line change after a service is approved |
| The email is drafted by script and sent by a person | Same gate as the site: the automation prepares, the editor publishes. The weekly run's rule against emailing anyone stays |
| Email text lives in the issue's front matter | One file per issue for the Sunday run to write and the editor to edit |
| New guarantee value, `guaranteed` | "Unknown" was being used for two different things: nothing reported, and reported without a named backer |
| Corrections printed on the issue, with dates | The method page promises it |
| Named `newsletter.py`, not `email.py` | A file called `email.py` in `scripts/` would shadow Python's own `email` module and break the link checker |
| Proposed changes to the Sunday run are listed, not applied | The saved automation runs from `main` tomorrow morning; changing its instructions before this merges would point it at a script that is not there yet |

**Limitations, failures, and workarounds**

| Issue | What happened | Workaround |
|---|---|---|
| Wrong claim carried over | An earlier session described the repo as private. It was made public from another thread | Checked the repo's visibility before writing; rewrote the answers without names |
| Branch drift | The PR #6 branch had picked up a merge commit from another thread | Reset to the remote branch and re-applied the one commit |
| Email account | The connected marketing account is another organisation's list and sender, and the connector cannot create a new list | Not used. Four services compared for the editor to choose from |
| House sites | Sotheby's lot pages show the estimate but no sold price; Phillips' terms page would not open | Monet price stays press-reported; Phillips' terms are marked unverified |
| Own error | The Popova was written up as if it had no guarantee, while the row's own note said every lot in that sale was guaranteed. The validator passed it | Corrected, and the validator now catches the pattern |
| Context limit | The session ran long enough that earlier steps were summarised. The summary's figures were treated as unverified | Re-opened the lot pages and the press report before printing a correction |
| Email layout | Drafted as HTML and plain text; only the plain text can be placed in the drafts folder through the connector | The HTML version is in `email/` for whichever service is chosen |

**Would land with an enterprise buyer**

- It audited its own published output, found it wrong in two places, and filed the correction with dates and a control to stop a repeat.
- It refused the convenient route twice: another organisation's mailing list, and a data collector that would break two sets of website terms. Both times it gave the compliant alternative and its cost.
- It treated its own summary of earlier work as unverified and went back to the sources before publishing.
- New services stayed behind an approval: the form is built, tested and switched off.

**Cost:** credit use not measured; check the usage page for this thread.

### Session 10, later the same evening: merge, service chosen, and a correction to a correction

| Step | Result |
|---|---|
| Merged PR #8 | On the editor's instruction. The deploy ran in under a minute. Checked on the live address in a fresh browser: corrections showing, lot numbers showing, sign-up form absent as intended, data table still sorting, no sideways scroll at phone width |
| Email service | The editor chose Buttondown. The form is already built for it. Switching it on needs one thing only he can do: create the account. Then one line in `src/config.json` |
| Found an error in the correction | The note published earlier in the session said nine sale cards had shown the guarantee as unknown. One card did; the other eight were data rows with no card. Found while checking the live page, where the new label appeared once, not nine times. Fixed and dated |

**Computer on its own vs. Ryan:** Ryan said "merge" and picked the service. Computer checked the live result against what it had claimed, caught its own overstatement, and opened the fix without being asked.

**Limit:** Computer cannot open an account with a new service on the editor's behalf; that step is his.

**Would land with an enterprise buyer:** the check after release is what found the error. The claim in the pull request and the page on the live address disagreed by a count of eight, and the agent reported it against itself.

### Session 10, last step: sign-up switched on

| Step | Result |
|---|---|
| Merged PR #9 | On the editor's instruction. Checked on the live address: the reworded correction is showing |
| Editor opened the Buttondown account | He sent the username in a two-word message. That was the one step only he could do |
| Form pointed at the service | One line in `src/config.json`. The form's small print and the method page now say that sign-ups go to Buttondown and are confirmed once by email, which the service requires |
| Checked the service's public page before switching on | The newsletter was still titled with the account holder's name, not the publication's. The site's rule is that the editor is unnamed, so the pull request says to rename it before merging |

**Computer on its own vs. Ryan:** Ryan created the account and said "merge". Computer read the service's public page instead of assuming the set-up was complete, and held its own pull request behind a setting it cannot reach.

**Limits:** no test sign-up was sent to the live service, because that would create a real subscriber record and a real email. The form's fields were checked against the service's documentation instead. The first real sign-up is the editor's to make.

**Would land with an enterprise buyer:** a standing rule written days earlier (keep the editor unnamed) was applied to a third-party page nobody asked it to look at.

## Session 11: sign-up live, Sunday run brought up to date (15 Nov 2026)

Just after midnight, nine hours before the first Sunday run.

| Step | Result |
|---|---|
| Merged PR #10 | On the editor's instruction. He had renamed the newsletter in the email service between the warning and the merge; the service's public page showed "Art Moves" when checked afterwards. The form is live on the home page and the issue page |
| Editor tested the sign-up | He signed up with his own address and reported that it worked. Computer did not submit one, since that creates a real subscriber |
| Sunday automation updated | The five changes listed as pending in `WEEKLY_RUN.md` were applied to the saved automation. Before the edit, the saved instructions were compared with the copy in the repo and matched exactly. After it, the saved text was read back and `WEEKLY_RUN.md` was regenerated from it, so the two cannot drift |
| Dry run of a second issue | In a throwaway copy, four rows were moved to a made-up Issue 2. Validation passed, the site built, the sign-up form appeared on the new page, and the email draft was written with fallbacks for the lines a draft might lack. Nothing from the dry run was committed |
| Postal address | The editor asked where it goes. Answered in the conversation: the email service's footer setting. No address has been added to the repo |

**Computer on its own vs. Ryan:** Ryan merged by instruction, tested the form, and gave the go-ahead on the automation in one dictated line. Computer read that line as a yes, said so in its reply, and made the change in a way that is easy to undo: the previous instructions are in this repo's history.

**Failures and limits:**

- The automation has still never run. A matching copy and a passing dry run show the instructions and the scripts agree; they do not show that an unattended run finishes.
- If this pull request is still open when the run starts, both will add to this log and one will need a small manual merge.
- The email service says its own lawyers read the US postal-address rule as applying to advertising, which it does not allow. That is the service's reading, not legal advice, and the address goes in anyway.

**Would land with an enterprise buyer:** the instructions that run unattended are kept as a file under version control, checked against the live automation before and after every change. Anyone can see what the agent is told to do each week and when that changed.

## Session 12: first unattended Sunday run, Issue 2 drafted (15 Nov 2026)

The scheduled automation ran on its own at 9:00 AM ET. Nobody was in the conversation.

| Step | Result |
|---|---|
| Set up | Cloned the repo, read the README, the about page, the schema, Issue 1 and the dataset. No issue pull request was open, so nothing was stacked. Branch `issue/002` |
| Window | 12 to 14 November 2026, the day after Issue 1's window through yesterday |
| Earlier-window pickups | Sotheby's Geneva jewels sales on 11 November were not in Issue 1 because their results came out after it was drafted. Seven lots added, all checked for an existing row first |
| Research | Christie's Shanghai results read from the house's own results pages; Sotheby's results from trade press, since Sotheby's pages do not show sold prices; Heritage from its press release. Each figure checked against a second outlet where one existed, and disagreements written into the row |
| Rows | 13 new: 8 jewelry, 4 fine art, 1 memorabilia. One buyer named (a jewellery firm, reported by National Jeweler citing Sotheby's) |
| Recheck of earlier anonymous rows | Issue 1's anonymous buyers searched again. None newly named. One row (the Bulgari Pink) gained a dated bidding note |
| Images | None added. The only lot photographs found were auction-house or news-agency pictures, which the image rule does not allow |
| Scripts | `fx.py` filled 13 rates, `validate.py` passed 47 rows, `build.py` wrote `site/002.html` with the home page leading on Issue 2, `newsletter.py` wrote `email/002.html` and `email/002.txt`. Nothing sent |
| Pull request | Opened from `issue/002`. Not merged |

**Computer on its own vs. Ryan:** all of it. Ryan's part is the Sunday edit pass and the merge.

**Failures and limits:**

- Sotheby's hides prices, so seven of the thirteen rows rest on press figures, several rounded to the nearest CHF 100,000 by one outlet and exact in another. They are marked medium or low confidence.
- Two figures could not be settled: the estimate on an 8.11-carat pink diamond (two ranges published) and whether Heritage's lightsaber price includes its fee (not stated). Both are flagged in the rows and the pull request.
- The email draft prints the house label "Other" before a city for houses outside the big three ("Other Dallas"). That is a template issue in `scripts/newsletter.py`, left alone because this run edits content, not scripts.
- Several large sales from Issue 1's window that Issue 1 missed (outside this run's rules for pickups) are listed in the pull request for the editor to decide on.

**Would land with an enterprise buyer:** the run held to rules written a week earlier with nobody watching. It left out an image it could have used, kept a weakly sourced claim out of the published text, and flagged its own uncertain numbers in the pull request instead of smoothing them over.

**Elapsed time:** not measured reliably inside the run; the thread timestamps have it. **Cost:** credit use not measured; check the usage page for this thread.

### Session 12, afternoon: Issue 2 published, Sunday run now publishes itself

| Step | Result |
|---|---|
| Merged PR #14 | On the editor's instruction. Deploy finished; the home page leads with Issue 2 and `/002` loads |
| Editor's decision | The Sunday run should merge and publish its own issue. With no readers yet, review before publishing slows iteration more than it protects anyone. He reads after publication instead |
| Automation updated | It now merges its own issue pull request only when validation passes, nothing failed, and nothing rests on one weak source; then it confirms the deploy. Any other pull request still waits for the editor. Email is still sent by hand |
| Selection and voice | The run now picks sales for story as well as price: flops, losses on resale, catalogue caveats, wild multiples, famous owners, odd objects, at any price, and looks in every category before saying a week was empty. Voice leads with who won, who lost and what went wrong, written to be read on a phone |
| Method page | It said a human approves every issue before publication. Reworded to say the editor reads every issue after it goes out, with dated corrections |
| `WEEKLY_RUN.md` | Regenerated from the saved automation after the edit |

**Computer on its own vs. Ryan:** Ryan made the call to drop the review step and gave the editorial direction. Computer chose the conditions under which the run may merge, and found the public method page claim that the change would make untrue.

**Would land with an enterprise buyer:** the human approval step was removed by the owner, but the agent still has explicit conditions under which it stops and waits, and the public page was corrected so it doesn't overstate the oversight.

## Session 13: price history and the three questions (15 Nov 2026)

**Asked for:** a data view a finance reader would recognise (a price chart and key statistics under each work, as on Google Finance), a clearer statement of what the site is for, and a view on reader tailoring and a trade service.

| Change | Detail |
|---|---|
| Price history | New optional `history` field on a sale: earlier changes of hands, oldest first, each with date, event, venue, price, basis and source. A sale with history gets a panel: current price, change since the last documented sale, an inline SVG chart, eight statistics and the full record. Hover or keyboard focus on a point shows that sale |
| Data filled in | De Kooning (2015 auction, 2018 private sale), Richter (2011 auction), Rothko (1992 auction), Kandinsky (1927, 1940, 1972, 2023), Bacon (1994, 2006, both private), and from Issue 2 the Romanov sapphire (1927, 1971, 1992, prices not reported) and Zao Wou-Ki's Mars (2019, a loss, one source). Every entry has a source |
| Rebased | Rebuilt on top of Issue 2 (#14) after it merged. The panel shows the full documented history for each work; no range buttons, at the editor's call |
| Data page | A Price history section above the table; works with a dollar comparison first |
| Home page | "Every issue asks" strip with the three questions |
| Method | The three questions, and a Price history section on what counts as a price and what the figures leave out |
| Checks | `validate.py` checks the history entries: fields, date format and order, event and basis values, sources |

**Decisions made by Computer, for the editor to check:**

- Annualized figures appear only when an earlier sale has a reported dollar price. The Kandinsky's 1940 and 1972 prices are in guilders and are shown without a return.
- HENI lists a 2002 Christie's New York sale of the Richter at $1.05m. The catalogue provenance does not mention it, so it is noted and left out of the chart.
- The Rothko's 1992 price is $264,000 with fees (Artnet), not HENI's $240,000, so both ends of the comparison include fees.
- No P/E or market-cap equivalent. A single work has no earnings and no float; the nearest honest measures are the multiple, the holding period and the annualized change.
- Not built: questionnaire, accounts, and any trade or consignment page. See the pull request for the reasoning.

## Session 14: Trade concept tab (15 Nov 2026)

**Asked for:** a separate tab that lays out a trade service as a possible expansion, not something to build: inherited art, sell at market value or trade it to a good home, custody in rented fine-art storage.

| Change | Detail |
|---|---|
| Trade page | New `src/pages/trade.md` built to `site/trade.html`, in the nav between Data and Method. Banner: a concept, not a service |
| Worked example | An anonymised family with inherited Robert Pilot paintings. Market figures from MutualArt and Cowley Abbott; Canada's export-control rule for paintings over CAD 15,000 flagged |
| Content | Who it would serve, a six-step trade flow, The RealReal's custody model and what carries over, what Art Moves would and would not check, illustrative fees, US barter tax, why it might not work, what would need to be true |
| Build | `markdown()` now renders pipe tables |

**Decisions made by Computer, for the editor to check:**

- The family is not named and is not identified as the editor's.
- The 5% a side fee is labelled illustrative. Canadian tax is not covered.
- Built on the price-history branch. Deleting that branch after #16 merged closed the first PR (#17); this was rebased onto `main` and reopened as #19. For stacked PRs, keep the base branch until the PR on top is retargeted.

## Session 15: question links and a wording pass (15 Nov 2026)

**Asked for:** links under all three home-page questions like the one under the second, cleaner wording for the second and third, and a read of the whole site and the recent pull requests for copy that sounds machine-written.

| Change | Detail |
|---|---|
| Question links | Each question on the home page ends with a link to its answer: Every sale (the table on Data), Price history (the panels on Data), This week's read (the Market signal section of the latest issue). The third follows whichever issue is latest |
| Section anchors | Every `##` section on an issue or page now has an id taken from its heading, so sections can be linked to |
| Questions two and three | Reworded on the home page and the Method page |
| Wording pass | 29 "Why it matters" lines, six sentences in Issue 2, three in Issue 1 and five on the Trade page. The pattern was slogan endings ("Rarity beat medium", "No story, no premium") and "this, not that" constructions |
| Claims removed | Five market-wide statements that no source on the row supported (Paris and early abstraction, postwar Italian art in Paris, British contemporary demand, online buying at seven figures, spinel) |

**Computer on its own vs. Ryan:** Ryan chose the feature and named the two lines that read badly. Computer picked the link targets, found the pattern across the rest of the copy, and decided which lines to leave alone.

**Decisions made by Computer, for the editor to check:**

- No figure, name or source changed. No correction notices were added, because nothing factual was corrected.
- Issue 2's title, "The story is the asset", is the same kind of slogan. It is left as published.
- Issue 2 says the Romanov sapphire has been to auction three times before. Its price history lists two auctions (1971, 1992) and a 1927 private sale through Cartier. Not changed here; needs a check against the sources.
- `email/002` was regenerated from the reworded issue. If that email has already gone out, the file no longer matches what was sent.
- The Sunday run's voice instructions are unchanged, so the same habits can come back next week.

**Would land with an enterprise buyer:** asked to check its own writing, the agent found unsupported claims as well as style problems and reported a possible factual inconsistency instead of quietly rewording it.

## Session 16: images on every sale, colour, and a build retrospective (16 Nov 2026)

**Asked for:** a bullet look back at how the site was built and where it got stuck, and a friendlier, more colourful design with an image on every sale, using the real lot images where possible and an AI image otherwise.

| Change | Detail |
|---|---|
| Images | All 47 sales now have an image. 43 are photographs of the exact lot; 4 are AI illustrations |
| Photo sources | Christie's lot pages (8) and press pages (2), HENI News (8), Phillips lot pages (7), MutualArt (2), JCK (2), and one each from Apollo, Art Centron, Smithsonian, Sotheby's International Realty CZ, Montre24, Robb Report, Classic Car Auctions, Broad Arrow, Hagerty, National Jeweler, Haute Living, La Revue du Luxe, ARTnews; the Kandinsky stays on Wikimedia Commons. None from sothebys.com |
| Illustrations | Monet, Saule pleureur; Printz desk; 51.79-carat spinel; 8.11-carat pink diamond. Only sothebys.com had photos of these. Each is marked "Illustration" on the image and "AI-generated for Art Moves. Not the work sold" in the caption, and shows a generic object, not the work |
| Data | New `image.kind` field: `photo` or `illustration`. The validator now rejects an illustration whose credit does not say AI-generated, and any image sourced from sothebys.com |
| Colour | One accent per category (red fine art, blue watches, pink jewelry, green cars, amber design, violet other) on chips, image walls and card edges. Warm paper background, pill navigation, sticky header |
| Home page | Headline beside the lead image; a strip of four numbers for the issue; sales as a grid of image cards, biggest price first; thumbnails on earlier issues |
| Issues and Data | Every featured sale sits on its category colour; the Data table has a thumbnail and category chip on every row |
| Method page | Images section explains the illustration rule and the colour key |

**Where it got stuck:** Christie's image server timed out from the cloud machine, and so did an image proxy. Workarounds, in order: HENI and MutualArt article pages, then images pulled out of Christie's press-release PDFs (matched to lots by reading the captions on each page), then a different download route that did reach Christie's lot images, which replaced seven small press-kit images with full-size ones. Four lots had photos only on sothebys.com, which is off-limits, so they got illustrations.

**Computer on its own vs. Ryan:** Ryan asked for images on every line and allowed AI fallbacks. Computer chose the sources, checked each image against its caption or lot page, picked the illustration style and the colour scheme, and decided which lots needed illustrations.

**Decisions made by Computer, for the editor to check:**

- Two images are matched by article context rather than an explicit caption: Kupka (Sotheby's Realty CZ) and the 8.63-carat pink diamond (JCK's lead image on an article about that stone).
- `WEEKLY_RUN.md` is unchanged, so next Sunday's rows will not get illustrations automatically; the image step there still says to run a sale without one when no photo is found.
- Image folder is now about 7 MB. Pages lazy-load images below the fold.

**Would land with an enterprise buyer:** when the obvious route was blocked, the agent found three others, verified each image against a caption before using it, and labelled every AI image so a reader cannot mistake it for the real lot.

## Explaining Computer to a customer new to AI agents

Based on this build:

Perplexity Computer is an assistant that does the work instead of describing it. You give it a goal in plain language. It plans the steps, searches and reads sources, writes and runs code on its own cloud machine, uses the accounts you connect (here, GitHub), and comes back with a finished thing: in this build, a live website, a sourced dataset of 34 sales and a first issue, inside a day. Three things make it safe to hand real work to. It shows its sources, so every number can be checked. It stops where you tell it to: nothing reached the live site without a person merging a pull request, and the weekly scheduled run is held to the same rule. And it tells you what it could not do: here it could not read one auction house's prices, guessed the site's framework wrong from the outside, and could not see a hosting setting, and each time it said so and offered a way round. Treat it like a capable new analyst. Give it a clear brief, access to the right systems and a review step, and it will take a multi-step job from research to a recurring process while you keep the final say.

## Session 14: home page intro and copy trims (15 Nov 2026)

| Change | Detail |
|---|---|
| Home page | One line above the latest issue saying what Art Moves is: "The week's biggest auction sales in art and luxury, explained for people who know money but not the art market." |
| Footer | Removed "Researched and drafted with Perplexity Computer; edited by a human." The Method link stays. How the issue is made is still described on the Method page |
| "Free" | Removed from the Sunday email section, the home page About blurb, the Method intro and the email footer |
| Sunday email section | Removed "in three minutes" and "Unsubscribe any time" |
| Email footer | Removed the "reply and say so" unsubscribe line; Buttondown adds its own unsubscribe link to every send |

## Session 15: share previews and polish (16 Nov 2026)

| Change | Detail |
|---|---|
| Link previews | Every page now has Open Graph and Twitter tags: title, description, canonical URL and an image (the issue's lead picture; other pages use the latest issue's). Pasted links show a card instead of a bare URL |
| Icon | `favicon.svg`, the three dots from the wordmark |
| Intro line | Back above everything on the home page; #23 had moved it below the hero |
| Houses and categories | New house keys `heritage` (Heritage Auctions) and `broad_arrow` (Broad Arrow), and category `memorabilia`. The lightsaber and both Las Vegas Ferraris no longer read "Other". Row ids are unchanged, so old links still work |
| Phones | One sale card per row, picture on the left, at 820px and below |
| 404 | `404.html` for any path that does not exist, instead of the home page. `/000` now returns 404 |
| Small fixes | The home hero image loads first (`fetchpriority="high"`) instead of lazily. The fourth stat is now the number sold above estimate instead of the number of categories. `favicon.svg` skips the visit-logging function |

## Session 17: Sunday run, Issue 3 built from main (6 Dec 2026)

The scheduled automation ran at 9:00 AM ET. Nobody was in the conversation.

| Step | Result |
|---|---|
| Set up | Cloned the repo and read the README, about page, schema, Issue 2 and the dataset. An earlier Issue 3 draft (PR #26, covering 16 to 29 November) was still open, so this run did not stack on it. It built from `main` on branch `issue/003-20261206` and covers everything since Issue 2 |
| Window | 15 November to 5 December 2026, plus one Heritage sale from 20 November |
| Carried over | 28 of the 36 rows in PR #26, after every source URL was opened again in this run. Sources that would not open (blocked pages) were dropped from the rows. Eight rows were cut to stay near the 40-row cap |
| New research | Christie's, Phillips and Sotheby's results for 1 to 5 December, Bring a Trailer, Heritage. Eleven new rows: 4 watches at Phillips, 2 at Christie's, 1 fine art and 2 design at Sotheby's Paris, 1 design at Christie's London, 1 car, 1 memorabilia |
| Recheck of earlier anonymous rows | Searched again for the buyers of the larger anonymous lots in Issues 1 and 2. None newly named. This was a spot check of the largest lots, not every row |
| Scripts | `fx.py`, `validate.py` (86 rows, 0 failing), `build.py` (`site/003.html`, home page leads with Issue 3) and `newsletter.py` (`email/003.html`, `email/003.txt`). Nothing sent |

**Decisions:**

- Not stacked on PR #26: one new issue covers the whole gap and the pull request says it replaces #26.
- Left out a Sotheby's Paris bookcase row because the only source listed the same price as another lot and the two could not be told apart.
- Kept the Heritage Carl Barks sale at low confidence because its page does not say whether $400,000 includes the buyer's premium.
- Left out a Koenigsegg buyer username. It is a site handle, not a reported name.

**Failures and limits:**

- Sotheby's pages hide prices, so Paris rows rest on trade press. Findartinfo and EFE agree on the Picabia price but one other outlet reported a lower figure, likely the hammer, which could not be opened.
- Several pages (Artnet, Reuters, NYT, Heritage) first returned blocked responses to a plain fetch and were read through the fetch tool instead.
- Only the Kandinsky has an image. No openly licensed image was confirmed for the new rows.
- Sotheby's Paris 2 December jewels results and Christie's London 1 December jewels results could not be confirmed, so no row.

**Computer on its own vs. Ryan:** all of it, including the merge decision under the step 9 rules.

**Elapsed time:** not measured reliably; the thread timestamps have it. **Cost:** check the usage page for this thread.

## Session 18: scheduled run, Issue 4 (15 Dec 2026)

The scheduled task ran on Tuesday 15 December, not Sunday; nobody was in the conversation. Research from Perplexity, verification and build by Claude.

| Step | Result |
|---|---|
| Set up | Cloned both repos, read the README, method page, schema, Issue 3 and the dataset. Issue 3 (PR #27) was the last merged issue. PR #26 (an earlier Issue 3 draft) is still open but was already replaced by #27; not touched. Branch `issue/004` |
| Window | 6 to 14 December 2026, plus Art Basel Miami Beach closing reports (one-time instruction) |
| Perplexity research | `research/2026-12-13.json` arrived with its `.done` marker and parsed against `schema.json`. 27 sale leads and 3 unsold leads. 18 sale leads became rows; 9 did not (3 of those are covered in prose with their source). The earlier file `research/2026-12-09.json` was also used as a lead list for 6 to 8 December lots |
| Own research | Added 9 rows Perplexity did not list: Phillips 6 December (Patek 2499 Second Series, two Journe lots), Julien's Thriller jacket and Motown 25 glove, Sotheby's Aivazovsky, RM Sotheby's Ferrari Monza SP2 and Aston Martin Valkyrie, Sotheby's Journe Black Label |
| Recheck of earlier anonymous rows | One search for newly named buyers from Issues 1 to 3; none found. Spot check, not every row |
| Scripts | `fx.py` (27 rows filled), `validate.py` (113 rows, 0 failing; one warning: the Diana dress buyer has no profile link), `build.py` (`site/004.html`, home page leads with Issue 4), `newsletter.py` (`email/004.html`, `email/004.txt`). Nothing sent |

**Decisions:**

- Fetching the URLs in the research file directly was refused by the fetch tool; pages were reached again through web search and read from there. Every published figure comes from a page read in this run.
- Dropped for lack of a confirming page: both Heritage Pokémon lots (only September and November sales found), Phillips design lots (only the pre-sale release found), Christie's Giacometti Caryatides table, the McQueen dress, Sotheby's La Dame Blanche, Lapin de Victoire and Grizzly Bear bench, Christie's van Huysum and Bellotto pairs.
- Lalanne results appear in prose only: Puck gives "more than $10 million" and "nearly $8.7 million", not exact prices.
- Canaletto pair kept out of the data: The Art Newspaper gives £3.7 million without a basis and Il Sole 24 Ore gives £4.1 million with fees. Covered in prose with the first figure.
- Thriller jacket and glove at low confidence: no source says whether the prices include the buyer's premium.
- Art Basel Miami Beach prices are dealer reports, attributed to the fair's own release; none entered the data or totals.
- No images added this week.

**Failures and limits:**

- First round of page fetches failed on a permission check for URLs that came from the research file. Fixed by searching for the same pages.
- Sotheby's prices rest on trade press; no house results pages were read.
- RM Sotheby's prices come from duPont REGISTRY and Khaleej Times, not the house release.

**Elapsed time:** about one hour.

## Session 19: scheduled run, Issue 5 (20 Dec 2026)

The scheduled task ran on Sunday 20 December at 8:37 AM ET; nobody was in the conversation. Verification, research and build by Claude.

| Step | Result |
|---|---|
| Set up | Both repos reachable. Read the README, method page, schema, Issue 4 and the dataset. No issue pull request open. Branch `issue/005` |
| Window | 15 to 19 December 2026, plus Heritage's 11 to 12 December trading card sale, whose results came out on 15 December after Issue 4 was drafted |
| Perplexity research | Missing: no `research/2026-12-20.done` in `ryanbwatt/art-moves-research` at run time. The newest marker is `research/2026-12-13.done`, already used for Issue 4. 0 leads received, 0 verified, 0 dropped |
| Own research | Full research by Claude. Searched results across Christie's, Sotheby's, Phillips, Bonhams, Heritage, Goldin, Fanatics, Koller, Artcurial, Dorotheum, watches, jewelry, cars and handbags. Four rows, all from Heritage's Trading Card Games Signature Auction, confirmed against Heritage's release plus Sports Illustrated, Boing Boing, Artdaily or ICv2 |
| Recheck of earlier anonymous rows | One search for newly named buyers of the Turner and Metsys from Issue 4 and the larger lots in Issues 2 and 3; none found. Spot check, not every row |
| Scripts | `fx.py` (4 rows filled), `validate.py` (117 rows, 0 failing; the existing warning on the Diana dress buyer link), `build.py` (`site/005.html`, home page leads with Issue 5), `newsletter.py` (`email/005.html`, `email/005.txt`). Nothing sent |

**Decisions:**

- Short issue: the week had no major fine art auctions that could be confirmed. Year-end totals from Sotheby's, Christie's, Phillips watches and Broad Arrow carry the market signal.
- Heritage prices recorded as `with_premium` at medium confidence: the release says lots "charged to" or "realized" a price and does not state the basis. Noted on each row.
- In prose only, not rows: Fanatics Pikamania Pikachu ($2.04 million) and Goldin Pop Culture Elite results (one trade site only); Koller's Monet pastel (no sale date or price basis on the pages read).
- Left out: a Prerelease Raichu at $450,000 that only one trade site lists and that conflicts with Heritage's own ranking; a Heritage Jordan card whose auction was still open on the page read.
- No images: no openly licensed image of the exact cards was found.

**Failures and limits:**

- Perplexity research file missing, as above.
- Le Journal des Arts and franceinfo refused the fetch tool (robots.txt); Koller's December results page did not open. Paris and Zurich December results are therefore thin.
- Heritage's release gives no estimates, so every row is `no_estimate`.

**Elapsed time:** about 40 minutes.

## Session 20: scheduled run, Issue 6 (27 Dec 2026)

The scheduled task ran on Sunday 27 December at 8:37 AM ET; nobody was in the conversation. Verification, research and build by Claude.

| Step | Result |
|---|---|
| Set up | Both repos reachable. Read the README, schema, validator, Issue 5 and the dataset. No issue pull request open. Branch `issue/006` |
| Window | 20 to 26 December 2026, plus late results from 16 to 21 December that came out after Issue 5 was drafted |
| Perplexity research | Missing: no `research/2026-12-27.done` (or any marker from the last 7 days) in `ryanbwatt/art-moves-research` at run time. The newest marker is `research/2026-12-13.done`, already used for Issue 4. 0 leads received, 0 verified, 0 dropped |
| Own research | Full research by Claude. Christmas week had no major sale that could be confirmed. Ten rows from late results: Heritage's Jordan Game Jersey card (Reuters via CP24, Sports Illustrated), Fanatics Collect's Pikamania Pikachu and Gourgeist and Goldin's Star Wars master set (PreGrade, Sports Illustrated), and six lots from AstaGuru's Historic Masterpieces sale in Mumbai (Business Today, PTI via The Hans India, India Art Review, James Henri, StupidDope) |
| Recheck of earlier anonymous rows | One search for a newly named buyer of the Turner from Issue 4; none found. Spot check, not every row |
| Scripts | `fx.py` (10 rows filled; INR rates from the ECB via Frankfurter), `validate.py` (127 rows, 0 failing; the existing warning on the Diana dress buyer link), `build.py` (`site/006.html`, home page leads with Issue 6), `newsletter.py` (`email/006.html`, `email/006.txt`). Nothing sent |

**Decisions:**

- AstaGuru prices recorded as `with_premium` at medium confidence, following the Heritage precedent in Issue 5: every source says "realised" or "fetched" and none states the basis. Noted on each row. AstaGuru is recorded as house `other`; INR is a new currency in the data.
- AstaGuru lots dated 19 December, the first day of a 19 to 21 December sale; no source gives the session. PTI gives 19 to 20 December; the other sources give 19 to 21.
- Bhattacharjee's Family of Man kept as a row below the $1 million fine art line under the record override.
- Pikamania Pikachu and the Star Wars master set were prose-only in Issue 5 on one trade site; Sports Illustrated now confirms both figures, so both are rows. Star Wars set at low confidence (no lot-level basis).
- Jordan card's prior record is disputed between sources (which copy, April 2026 or October 2025); both are noted on the row.
- In prose only, not rows: Goldin's Gourgeist at $884,500 (one source); other Heritage lots from the same night (one source).
- No images: no openly licensed image of the exact lots was found.

**Failures and limits:**

- Perplexity research file missing, as above.
- Artdaily (Koller), CNBC, ThePrint and Sports Collectors Daily refused the fetch tool. Koller's Monet pastel stays out for a second week.
- No house results page was read for any row; every price rests on press.

**Elapsed time:** about 45 minutes.
