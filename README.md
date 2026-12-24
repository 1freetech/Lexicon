# Lexicon

### ⬇️ [Download the latest release here](https://github.com/1freetech/Lexicon/releases/latest/download/Lexicon.exe)

**Lexicon.exe** for Windows: one file, double-click to run, no Python needed. If Windows SmartScreen appears, choose **More info**, then **Run anyway**. Release notes and checksum: [latest release page](https://github.com/1freetech/Lexicon/releases/tag/desktop-latest).

**Linux (x86-64):** [Download Lexicon-linux-x86_64.tar.gz](https://github.com/1freetech/Lexicon/releases/download/linux-latest/Lexicon-linux-x86_64.tar.gz). Extract the archive and run `./Lexicon` inside the extracted folder. No separate Python installation is required; use a compatible graphical desktop and glibc 2.35 or newer. The [Linux release](https://github.com/1freetech/Lexicon/releases/tag/linux-latest) contains the SHA-256 checksum and packaged GUI smoke report. The Windows release remains the default latest release.

A source of knowledge for all things that encompass Bitcoin with an emphasis on Bitcoin Mining. 
Over the course of 4+ years working within the Bitcoin Mining Inudstry, there seems to be a lack of a central source of information specifically for Bitcoin Mining. 
There are evangelists and orators and book writers that speak well on the economics and social dynamics of bitcoin, but we need a better source of Truth for technical Bitcoin Mining terminology.
Insert 'The Lexicon'
This is the first of many versions of The Bitcoin Lexicon. There may be terms missing. 
I invite you to download and retrofit this Lexicon. 
Being that Bitcoin is a multidisciplinarian subject, it is practical to have experts from different fields contribute to the lexicon. 
If a person wanted to learn more about Bitcoin mining terms and phrases, this is a great place to start!

## Previous version: Lexicon64 (December 4, 2026)

Run `python Lexicon64.py` from the repository directory with Python 3 and Tkinter installed. Keep `Lexicon61.py` and `Lexicon62.py` alongside it. Version 64 preserves the prior cumulative dictionary, includes the version 63 definitions, and adds 69 source-linked candidate definitions from 16 published BitcoinVersus.tech technical lessons and engineering articles. Existing normalized entries are not overwritten. New entries display their engineering category and article URL in the existing dark/neon search interface.

This is a targeted technical update, not an exhaustive archive-wide audit. The separate PEI reference remains in `pei_definitions.json`.

[Open Lexicon64.py](Lexicon64.py) · [Article audit](ARTICLE_LEXICON_AUDIT.md)

## Lexicon65 — electrical engineering fundamentals (December 5, 2026)

Previous version: [Lexicon65.py](Lexicon65.py). Adds 93 source-linked entries across eight foundational electrical engineering topics from OSEEC lessons 002–008 and 012. Three already-covered candidates (ampere/amps, capacitor, inductor) were excluded. The previous versions remain unchanged. Run `python Lexicon65.py` with Python 3 and Tkinter, retaining `Lexicon61.py` and `Lexicon62.py` in the same directory. Use `python Lexicon65.py --check` for a headless dictionary-merge and metadata check.

## Lexicon66 — foundational physics and electricity

Previous version: [Lexicon66.py](Lexicon66.py). Adds 68 introductory definitions across matter and charge, energy and work, electricity and circuits, fields and potential, thermal physics, and energy measurement. Standard physical meanings are distinguished from earlier broader economic definitions of work and power. OpenStax College Physics 2e is used as supplementary textbook context; earlier BitcoinVersus.tech lesson citations remain intact. Run `python Lexicon66.py` with Python 3 and Tkinter; keep `Lexicon61.py` and `Lexicon62.py` in the same directory. Use `python Lexicon66.py --check` for a headless merge check.

## Lexicon67 — Fiber optics technician and engineering expansion

Previous version: [Lexicon67.py](Lexicon67.py). Adds 324 source-linked entries: 287 covering fiber technician/engineering and networking lesson topics and 37 supplementary terms with related lesson links. Covers 43 published BitcoinVersus.tech lessons across OSFOTC, OSFOEC and OSNTC. Topics include optical physics, safety, connectors, splicing, cabling, OTDR and OLTS testing, multimode certification, transceivers, WDM, coherent optics, optical transport, sensing and 800G diagnostics. Earlier dictionaries and versions remain intact. Run `python Lexicon67.py` with Python 3 and Tkinter, retaining Lexicon61.py and Lexicon62.py alongside it; `python Lexicon67.py --check` performs the headless merge checks. Existing entries are not overwritten. Related-lesson citations for supplementary terms are contextual references, not evidence that the exact terms appeared in those articles.

## Lexicon68 — Photovoltaic engineering

Previous version: [Lexicon68.py](Lexicon68.py). Adds 178 source-linked definitions organized around the University at Buffalo [Solar Energy for Engineers, Architects and Code Inspectors](https://www.coursera.org/specializations/solar-energy) specialization, supplemented by U.S. Department of Energy and Sandia PV Performance Modeling Collaborative references. Covers PV fundamentals, cell physics, solar resource, electrical characteristics, sizing, mounting, performance, compliance and economics. Curriculum alignment is based on public course descriptions, not a complete extraction of course transcripts. Run `python Lexicon68.py` with Python 3 and Tkinter, keeping Lexicon61.py and Lexicon62.py alongside it; `python Lexicon68.py --check` performs headless dictionary checks. Existing definitions remain intact.

## Lexicon69 — redesigned interface

Previous version: [Lexicon69.py](Lexicon69.py). This is a design release. The dictionary is the same as Lexicon68 (2,252 searchable terms), with a new interface:

- **Two-pane layout:** search and results on the left, a reading card on the right.
- **Rounded search bar** that glows neon green when focused, with a clear button.
- **Two-line result rows** showing each term with its subject area (Fiber optics, Photovoltaics, Hashboard repair…), plus hover and selection highlights.
- **Reading card** with a category chip, large title, comfortable body text and your search words highlighted. A clickable **source link** and an **Open source** button appear for sourced terms, plus **Copy** and **Random**.
- **Pictures and videos under each definition.** 455 terms show a freely licensed picture from the matching Wikipedia article. Matches use exact titles and were reviewed for relevance, and off-topic matches were removed. Each picture is credited with its author and license and links to its Wikimedia Commons page. 445 terms show up to three YouTube videos embedded in their BitcoinVersus.tech source lesson, with thumbnails; clicking one plays it in your browser. Every term also has **Find videos** and **Find images** buttons. Media data lives in `lexicon_media.json`, and downloads are cached in `~/.lexicon_cache`, so a term opens instantly the next time.
- **Spotlight** opens a random term in full on launch, usually one with a picture. The **Explore** list includes recently viewed terms, and ↻ reshuffles it.
- **Keyboard shortcuts:** Enter, ↑/↓, Ctrl+L search, Ctrl+R random, Ctrl+Shift+C copy, Esc clear, Ctrl+Q quit.
- **Fonts** use Inter, Segoe UI or SF Pro when available, with a monospace accent (JetBrains Mono, Cascadia or Consolas).

**Startup fix:** versions 63–68 stop at launch with `RuntimeError: Lexicon63 contains existing terms: ideality factor`, because that term was later added to Lexicon61.py. Lexicon69 keeps the Lexicon61 definition and skips the duplicate instead of stopping.

## Lexicon70 — laws of thermodynamics

Previous version: [Lexicon70.py](Lexicon70.py). It has the Lexicon69 interface and adds the laws of thermodynamics:

- **Rewritten:** *first law of thermodynamics*. The old one-line formula is replaced with a plain-language explanation and a note on why it matters for mining (every watt an ASIC draws becomes heat).
- **Added (7):** *zeroth*, *second* and *third law of thermodynamics*, an overview entry, *laws of thermodynamics*, and the three concepts they rely on: *entropy*, *thermal equilibrium* and *absolute zero*.
- Each entry cites an OpenStax textbook section (College Physics 2e or Chemistry 2e), includes a **WHY IT MATTERS** note tied to mining and data-center work, and shows its own freely licensed diagram from Wikimedia Commons. Entropy shows a slow-motion video of a teacup shattering.
- Searching **thermodynamics** now lists all four laws. The dictionary has 2,260 keys.

## Lexicon71 — Softwar key terms

Previous version: [Lexicon71.py](Lexicon71.py). It adds **70 key terms from Jason P. Lowery's MIT thesis** *Softwar: A Novel Theory on Power Projection and the National Strategic Significance of Bitcoin* (System Design and Management Program, February 2023; [DSpace@MIT](https://hdl.handle.net/1721.1/153030); licensed CC BY 4.0).

- **Core theory:** power projection, Softwar, Power Projection Theory, physical power projection, primary value-delivered function, proof-of-power, proof-of-real, bitpower, electro-cyber power projection.
- **Power projection in nature (ch. 3):** primordial economics, benefit-to-cost ratio of attack (BCRA), benefit of attack (BA), cost of attack (CA), prosperity margin, hazardous BCRA level, CCCH environment, survivor's dilemma, strategic Schelling point, bowtie notation, infinitely prosperous organism, bounded prosperity trap, innovate or die, cooperate or die, dominance hierarchy, physical-power-based (PPB) resource control, domestication, feed and breed the powerful first, antlers.
- **Power projection in human society (ch. 4):** abstract power, abstract power hierarchy, abstract-power-based (APB) resource control, bi-directional abstract thinking, realness-verification algorithm, shared abstract reality, god-king, neo god-king, belief-system attack vector, cycle of human history, hypostatization, honeypot security problem, war as a proof-of-work protocol, warfare as a blockchain, war vs. law, mutually assured destruction, kinetic ceiling, kinetic stalemate.
- **Power projection in cyberspace (ch. 5):** general-purpose state mechanism, physically constraining software, deliberately inefficient state mechanism, physical cost function protocol, superfluously costly control signals, proof-of-power wall, electro-cyber dome, planetary-scale computer, chain down, proof-of-work, proof-of-stake, decentralized in name only (DINO), there is no second best, Gabriel's horn paradox, Byzantine generals problem, strangler pattern.
- **Strategy & policy:** national strategic security dilemma, four national strategic security hazards, systemic-level analytical bias, kinetic power projection paradox, mutually assured preservation (MAP), hash force, electro-cyber militia, grounded theory.

Every definition is written in the Lexicon's own words. Each one cites the thesis section where the term is introduced, shows a **WHY IT MATTERS** note tied to Bitcoin mining, and appears under a **Softwar** category chip. Lowery's ideas are presented as his arguments: Softwar is a proposed theory, and the military framing is disputed. General terms such as proof-of-work, proof-of-stake and mutually assured destruction are defined neutrally first, followed by Lowery's view. Fourteen entries have freely licensed Commons pictures. Searching **softwar** brings up the Softwar entries. Search now also ignores spaces and hyphens, so *bit power* finds **bitpower** and *proof of work* finds **proof-of-work**.

**Windows, one click:** download `Lexicon.exe` from the [latest release](https://github.com/1freetech/Lexicon/releases/tag/desktop-latest) and double-click it. It is a single file with the dictionary, picture/video list and Pillow built in, so Python is not needed. The build is not code-signed, so if Windows SmartScreen appears, choose **More info**, then **Run anyway**. The **Lexicon Windows EXE** workflow builds it, self-tests it on Windows, and publishes it whenever `main` changes.

From source: run `python Lexicon71.py` with Python 3 and Tkinter, keeping `Lexicon61.py`, `Lexicon62.py` and `lexicon_media.json` alongside it. PNG and SVG-based pictures display without extras. For JPEG photos and video thumbnails, install Pillow with `pip install pillow`; without it, those pictures open in your browser when clicked. Videos open on YouTube; playing them inside the window would require the VLC player. `python Lexicon71.py --check` runs the headless dictionary checks. The **Lexicon check** GitHub workflow also opens the window on a virtual display and saves screenshots as a build artifact.


## Lexicon72 — BitcoinVersus.tech stories and lessons (December 17, 2026)

Current version: [Lexicon72.py](Lexicon72.py). Adds 89 screened, source-linked candidate definitions drawn from 45 published technical stories and lessons since the December 6 repository checkpoint. Covers mining fleet efficiency, Power Efficiency Theory’s proposed lag-decay model, quantum computing, AI hardware, networking, fiber optics, data-center operations, electrical engineering, semiconductors, energy and programming. All prior versions and existing definitions are retained; the runtime merge skips normalized duplicates. See [the source audit](LEXICON72_SITE_AUDIT.md) for article IDs and links. This is a targeted review, not an exhaustive full-text audit of the 1,528 posts published in the interval.

Run `python Lexicon72.py --check` for headless validation or `python Lexicon72.py` to open the existing desktop interface. Retain `Lexicon61.py`, `Lexicon62.py`, and `lexicon_media.json` alongside it. The Windows build and Linux GUI checks now target version 72. Existing media remains unchanged.
