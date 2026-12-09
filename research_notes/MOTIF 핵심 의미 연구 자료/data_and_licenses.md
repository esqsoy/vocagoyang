# Lexical data sources for polysemous-word core-meaning entries: what each has and what each license allows

Scope: sources a free, public GitHub Pages vocabulary app (public repo) could use for, per English word, (a) the list of senses and their relative frequency, (b) CEFR learner level per sense, (c) etymology, (d) example usages. The project writes its own Korean core-meaning sentences. All pages were checked on 2026-12-09 unless another date is given. Several official pages (wordnet.princeton.edu, etymonline.com, english-corpora.org) sat behind a Cloudflare "Just a moment... Enable JavaScript and cookies" challenge and returned HTTP 403 to automated fetches that day. Where the primary text could not be read, the notes say so; nothing below is legal advice.

Quick map (details and sources are in the sections below):

| Source | Senses | Sense frequency | Sense-level CEFR | Etymology | Examples | License (short) | Public-repo redistribution |
|---|---|---|---|---|---|---|---|
| Etymonline | partial | no | no | yes | some | Proprietary | No (consult/paraphrase only) |
| Wiktionary / kaikki | yes | no | no | yes | yes | CC BY-SA 4.0 + GFDL | Yes, with attribution + share-alike |
| Princeton WordNet 3.0 | yes | tag counts (old) | no | no | short | WordNet License (permissive) | Yes, keep notice |
| Open English WordNet 2025 | yes | not stated | no | no | short | CC BY 4.0 (+ WordNet License) | Yes, attribute both |
| English Vocabulary Profile | yes (guidewords) | no | **yes** | no | learner examples | Cambridge terms (not readable) | Unclear, assume no |
| COCA / wordfrequency.info | no | no (lemma only) | no | no | no | Proprietary; free top 5,000 | Re-posting needs source credit |
| BNC | no | no | no | no | corpus text | BNC User Licence | No, beyond fair dealing |
| OED | yes | no | no | yes | yes | Subscription, proprietary | No |
| Oxford 3000/5000 | no | no | word level | no | no | OUP (terms not found) | Unclear |
| CEFR-J 1.6 / OLP | no | no | word+POS level | no | no | Free incl. commercial, cite | Yes, with citation |
| Octanove C1/C2 | no | no | word+POS level | no | no | CC BY-SA 4.0 | Yes, attribution + share-alike |
| NGSL | no | rank | no | no | no | "Creative Commons" (version not confirmed) | Probably, version to confirm |
| SUBTLEX-US | no | word form | no | no | no | No license found | Unclear |
| OntoNotes 5.0 | yes | sense-tagged corpus | no | no | corpus | LDC agreement | No |
| 한국어기초사전 (KRDICT) | Korean headwords | no | no | no | yes | CC BY-SA 2.0 KR (reported) | Yes, with attribution + share-alike (to confirm) |

## 1. Etymonline (Online Etymology Dictionary, Douglas Harper): license, terms on quoting and scraping, citation

### Takeaway
Etymonline is proprietary. Its Terms of Service claim proprietary rights in the content and restrict unauthorized reuse. Use it only to consult and cross-check, write etymologies in your own words, never scrape it or copy entries into the repo, and add a short "source consulted" credit. The exact wording of the terms could not be read on 2026-12-09 because of the Cloudflare block.

### Cited Findings
- The Wikipedia infobox lists Etymonline's content license as **"Proprietary"**. — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)
- Wikipedia summarizes the terms this way: "According to its terms of service, the site asserts proprietary rights in its content and restricts unauthorized reuse of its material." It cites etymonline.com/legal/terms, retrieved February 8, 2026. — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)
- The owner is Harper Family LLC, and the creator is Douglas R. Harper. — [Wikipedia: Etymonline](https://en.wikipedia.org/wiki/Etymonline)
- The Terms of Service live at `https://www.etymonline.com/legal/terms`. Per a search-engine summary, they cover accounts, paid subscriptions, service changes, intellectual property, liability limits and governing U.S. law. The revision date appears at the bottom of the page. — [Etymonline – Terms of Service](https://www.etymonline.com/legal/terms) (seen through the search index; a direct fetch returned HTTP 403 behind Cloudflare on 2026-12-09)
- The site sells a paid subscription called "Etymonline Premium". — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)
- Harper's core sources are the *Oxford English Dictionary*, the *Barnhart Dictionary of Etymology*, works by Ernest Klein and Ernest Weekley, and PIE references such as Calvert Watkins. The site "maintains a published bibliography" but "does not attribute individual citations". — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)
- Jatowt and Duh describe Etymonline as "a compilation drawing on numerous published sources". A 2023 review by Ibrahim Halil Topal (*Technology in Language Teaching & Learning*) assessed its pros and cons for learners and educators. — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)

### Inferences
- **Clearly prohibited (by inference from "restricts unauthorized reuse")**: copying entry text into the app or the public repo, bulk-downloading or scraping entries, and building a dataset from them.
- **Likely acceptable**: reading entries to inform your own Korean explanation, stating short etymological facts in your own words (for example "from Latin *portare* 'to carry'"), and linking to the entry page. Facts are generally not protected by copyright, but the wording and the selection in Harper's entries are. Treat a short verbatim quote as a fair-use/quotation question to keep to a minimum, not as permitted by license.
- Etymonline is a secondary compilation (OED, Barnhart, Klein, and others) that does not cite sources line by line. Cross-check each etymology against Wiktionary, which is reusable under CC BY-SA, before writing the Korean version. Where the two disagree, flag the claim rather than pick one.
- A practical credit line (not taken from Etymonline's own guidance, which could not be read): "어원 참고: Online Etymology Dictionary (etymonline.com, Douglas Harper), 열람일 YYYY-MM-DD", plus a link to the entry URL `https://www.etymonline.com/word/{word}`.

### Gaps
- The exact text of the Terms of Service (IP clause, scraping and automation clause, revision date) could not be retrieved. Direct fetch and Wayback both failed on 2026-12-09. Someone should read it in a normal browser before relying on any quoting practice.
- No official Etymonline citation format was found.
- No evidence was found of a public API or licensing program.

## 2. Wiktionary (CC BY-SA 4.0 / GFDL): definitions, etymologies, dumps (kaikki.org / wiktextract), share-alike implications

### Takeaway
Wiktionary is the only large source here with senses, etymologies and examples that may be redistributed in a public repo. The price is attribution plus share-alike: anything adapted from it, including Korean paraphrases of its glosses, must be released under CC BY-SA 4.0 (or the GFDL). kaikki.org/wiktextract supplies machine-readable JSONL that is refreshed weekly. Wiktionary gives no sense frequencies and no CEFR levels.

### Cited Findings
- Wiktionary text is "dual-licensed to the public under both the Creative Commons Attribution-ShareAlike 4.0 International License" and the GNU Free Documentation License (GFDL "Version 1.1 or any later version", with no invariant, front-cover or back-cover texts). — [Wiktionary:Copyrights](https://en.wiktionary.org/wiki/Wiktionary:Copyrights)
- The grant: "Permission is granted to copy, distribute and/or modify the text of all Wiktionary entries" under those licenses. Reuse under CC BY-SA must use a license that is "the same, similar, or compatible", and attribution must not suggest endorsement. — [Wiktionary:Copyrights](https://en.wiktionary.org/wiki/Wiktionary:Copyrights)
- Under the GFDL, reusers must license their material under the GFDL, acknowledge authorship and give access to the "transparent copy" (the wiki text). This can be met by "providing a conspicuous link back to the home of the article" at wiktionary.org. — [Wiktionary:Copyrights](https://en.wiktionary.org/wiki/Wiktionary:Copyrights)
- Some material inside Wiktionary was used under permission or fair use and keeps its own terms. For those articles, reusers "must comply with the separate copyright terms for that material as well". This applies to dated quotations in particular. — [Wiktionary:Copyrights](https://en.wiktionary.org/wiki/Wiktionary:Copyrights)
- Under CC BY-SA, anyone who remixes, transforms or builds on the material must distribute their contributions under the same license. Attribution means credit, a link to the license, and a note of any changes. — [Creative Commons BY-SA deed](https://creativecommons.org/licenses/by-sa/4.0/) (general CC BY-SA terms as summarized in search results; Wiktionary uses 4.0)
- **kaikki.org (wiktextract) downloads.** The English-edition dump is dated 2026-10-01. The full raw JSONL is 24.8 GB (2.9 GB compressed). Raw data is updated "usually at least once a week". Other editions are offered too, including Korean and Simple English. The older post-processed per-language downloads "are deprecated and will be removed". The raw-data page does not state a data license. — [kaikki.org raw data](https://kaikki.org/dictionary/rawdata.html)
- kaikki asks users to cite: Tatu Ylonen, "Wiktextract: Wiktionary as Machine-Readable Structured Data", *Proceedings of LREC 2022*, pp. 1317–1325. It also says links to kaikki.org pages "would also be greatly appreciated". — [kaikki.org raw data](https://kaikki.org/dictionary/rawdata.html)
- Wiktextract (the extractor code) is under the MIT license: "This package is free for both commercial and non-commercial use". Certain test files are under the Wiktionary license (CC-BY-SA or GFDL). The extracted *data* stays Wiktionary content. — [wiktextract README](https://github.com/tatuylonen/wiktextract/blob/master/README.md); [wiktextract LICENSE](https://github.com/tatuylonen/wiktextract/blob/master/LICENSE)
- Fields extracted per word and POS: a list of `senses` (glosses and tags), `etymology_text` ("etymology section as cleaned text") with `etymology_templates`, and per-sense `examples` (with optional `ref` source reference and `type` of `example` or `quotation`). Also translations, pronunciations with audio links, forms, and semantic relations (hypernyms, derived terms, and so on). — [wiktextract README](https://github.com/tatuylonen/wiktextract/blob/master/README.md)

### Inferences
- **Clearly allowed**: storing Wiktionary or kaikki-derived sense lists, etymologies and examples in the public repo and showing them in the app, provided you give attribution (link to each entry or to Wiktionary plus a list of entries used) and a CC BY-SA 4.0 notice, and you mark that the material was changed.
- **Share-alike reach**: a Korean sentence that translates or closely paraphrases a Wiktionary gloss or etymology is probably an "adaptation" and must also be released under CC BY-SA 4.0. Korean core-meaning sentences written independently, using Wiktionary only as one reference among several, are much less likely to count as adaptations. The safest structure is to keep Wiktionary-derived fields in a clearly marked CC BY-SA data file (for example `data/wiktionary-derived.json` with a LICENSE note). Keep original project text separate, and decide whether the whole word book will simply be CC BY-SA, which is easiest for a free public app.
- Usage examples tagged `type: quotation` with a `ref` are often quotations from copyrighted books or news. Wiktionary includes them under quotation or fair-use grounds, so copying them into a student app is riskier. Prefer `type: example` sentences, which are written by editors, or write new ones.
- The order of Wiktionary senses is editorial. It is not frequency-ranked (see Gaps), so it cannot stand in for "relative frequency".

### Gaps
- No official Wiktionary statement was found on how senses are ordered (historical, logical or frequency-based).
- The date English Wiktionary moved from CC BY-SA 3.0 to 4.0 is not stated on the Copyrights page.
- kaikki.org states no explicit license for its JSONL. By inheritance it falls under Wiktionary's terms, but kaikki does not say so on that page.

## 3. Princeton WordNet, Open English WordNet, sense ordering vs frequency, SemCor tag counts (cntlist)

### Takeaway
Both Princeton WordNet 3.0 (permissive WordNet License) and Open English WordNet (CC BY 4.0) may be redistributed in a public repo with attribution. WordNet's sense numbers and `tag_cnt` values are the only free, *sense-level* frequency signal. They come from SemCor tagging frozen in 2001 over a small corpus, and Princeton itself says they "should not be construed as an accurate indicator of frequency of use".

### Cited Findings
- **Princeton WordNet 3.0 License**: "Permission to use, copy, modify and distribute this software and database and its documentation for any purpose and without fee or royalty is hereby granted, provided that you agree to comply with the following copyright notice and statements, including the disclaimer, and that the same appear on ALL copies of the software, database and documentation, including modifications that you make for internal use or for distribution." Notice: "WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved." Also: "The name of Princeton University or Princeton may not be used in advertising or publicity pertaining to distribution of the software and/or database." — [WordNet 3.0 LICENSE](https://wordnetcode.princeton.edu/3.0/LICENSE) (the HTML license page at wordnet.princeton.edu/license-and-commercial-use returned 403 on 2026-12-09)
- **Open English WordNet (OEWN)**: "a fork of the Princeton WordNet developed under an open source methodology. The quality and veracity of the resource may differ from the Princeton Wordnet". — [OEWN README](https://github.com/globalwordnet/english-wordnet)
- OEWN license: "This resource is derived from Princeton WordNet under the WordNet License and further developed under the Creative Commons Attribution 4.0 International License. You may share and adapt this resource providing attribution is given to both Princeton WordNet and the Open English Wordnet team." Copyright line: "Copyright (c) 2019-present, The Open English WordNet Team." — [OEWN LICENSE.md](https://github.com/globalwordnet/english-wordnet/blob/main/LICENSE.md)
- OEWN releases: the 2025 Edition and the 2025 Plus edition were both released 31 December 2025, in LMF (XML), JSON (new from the 2025 editions), RDF and WNDB formats. Earlier editions are 2024, 2023, 2022 and 2021. — [OEWN README](https://github.com/globalwordnet/english-wordnet)
- **Sense ordering (WordNet 3.0 docs, wndb(5WN))**: "Senses in WordNet are generally ordered from most to least frequently used, with the most common sense numbered 1. Frequency of use is determined by the number of times a sense is tagged in the various semantic concordance texts. Senses that are not semantically tagged follow the ordered senses. The tagsense_cnt field for each entry in the index.pos files indicates how many of the senses in the list have been tagged." — [WordNet 3.0 distribution, doc/man/wndb.5](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz) (online equivalent: https://wordnet.princeton.edu/documentation/wndb5wn)
- wn(1WN) adds: "Note that this ordering is only an estimate based on usage in a small corpus." — [WordNet 3.0 distribution, doc/man/wn.1](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz)
- **cntlist(5WN)**: the file lists "number of times each tagged sense occurs in a semantic concordance, sorted most to least frequently tagged", with lines in the form `tag_cnt sense_key sense_number`. "Only senses that are tagged in a concordance are in the concordance's cntlist file." — [WordNet 3.0 distribution, doc/man/cntlist.5](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz) (online: https://wordnet.princeton.edu/documentation/cntlist5wn)
- **Age and limits, from Princeton's own note**: "Princeton no longer maintains or releases the Semantic Concordance files. The cntlist file used to order the senses in WordNet 3.0 was generated from the Semantic Concordance files at the point that they were last updated in 2001. In general, the order of senses presented usually reflects what the user would expect, however sense ordering is now less reliable than in prior releases and should not be construed as an accurate indicator of frequency of use." — [WordNet 3.0 distribution, doc/man/cntlist.5](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz)
- senseidx(5WN): each `index.sense` line has `sense_key synset_offset sense_number tag_cnt`. "A tag_cnt of 0 indicates that the sense has not been semantically tagged." — [WordNet 3.0 distribution, doc/man/senseidx.5](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz)

### Inferences
- WordNet is usable as a **sense inventory and a rough first-sense prior**. For a polysemous word, the rank of `tag_cnt` among its senses gives a crude "which sense is most common" signal. Many senses will have `tag_cnt` 0 or tiny counts, and the counts reflect 1990s American written English (SemCor, a Brown Corpus subset), not teenage learner input.
- WordNet senses are very fine-grained (for example dozens of senses for *run* or *take*), and its glosses are terse. It is a poor direct source for Korean core meanings. It is more useful for grouping and checking than for display.
- If the app ships WordNet-derived data (sense lists, glosses, counts), include the WordNet 3.0 notice in the repo. For OEWN, also credit "Open English WordNet team" with a CC BY 4.0 link. Neither license is share-alike, so the project's own text is unaffected.
- OEWN appears to keep WordNet-style sense data (it ships WNDB format). Whether its sense order still follows the 2001 SemCor counts, or has been re-sorted, is not documented in the README (see Gaps).

### Gaps
- OEWN documents nothing about sense ordering or frequency counts in its README and LICENSE.
- SemCor's size and composition (number of tagged tokens) could not be verified with a source in this session.
- No source was found here for newer free sense-frequency resources, such as counts from sense-tagged corpora beyond SemCor (for example in UFSAC or Raganato et al.'s WSD evaluation framework) or LLM-based sense-distribution estimates. Worth a follow-up search if sense frequency is central.

## 4. English Vocabulary Profile (EVP, Cambridge): sense-level CEFR, access, terms, storing the data

### Takeaway
The EVP is the one resource that assigns **CEFR levels per sense** (guideword plus level, with learner examples). It is a proprietary Cambridge/English Profile resource whose current terms could not be retrieved. On 2026-12-09 the old englishprofile.org EVP and terms URLs returned 404 on a rebuilt site. Treat it as **consult-only**: look up a word's sense levels manually to inform decisions, but do not scrape it, store its data or publish its data in the public repo.

### Cited Findings
- EVP entry structure: "Each EVP entry includes a base word, a guideword, its CEFR level(s), manually assigned PoS, topic, and additional details such as learner and dictionary examples in context." The British English section "includes 15671 entries corresponding to 6747 unique words. The difference arises because some words have multiple meanings or grammatical functions". — [Bannò, Knill & Gales, BEA 2025, "Exploiting the English Vocabulary Profile for L2 word-level vocabulary assessment with LLMs"](https://aclanthology.org/2025.bea-1.45)
- Sense-level levels, with an example: "the noun *aim* is classified solely as B1 … whereas the verb *aim* spans levels A2, B2, C1, and C2 depending on context". Also: "Among all entries, when distinguishing by PoS, 62.24% have more than one CEFR level. However, when considering only unique base words, this proportion drops to 29.21%." — [Bannò et al. 2025](https://aclanthology.org/2025.bea-1.45)
- Evidence base: the EVP "is grounded in extensive research using the Cambridge Learner Corpus". "About 95% of the section of the EVP we considered … has examples taken from L2 learner writing, many of which also contain grammatical errors." The paper calls the EVP "a publicly available reference" at englishprofile.org. — [Bannò et al. 2025](https://aclanthology.org/2025.bea-1.45)
- History: a 2012 article ("Completing the English Vocabulary Profile: C1 and C2 vocabulary") reports that public access was then limited to the A and B levels. A 2017 Japanese article says free use required creating an account with an email address. — [Cambridge Core: Capel 2012](https://www.cambridge.org/core/product/418955FC7ED2455E98A499BC40C2C816); [Kyushu Univ. repository, 英語教育 2017年2月号](https://api.lib.kyushu-u.ac.jp/opac_download_md/1932350/英語教育2017年2月号_EVP_内田_改.pdf) (both as summarized in search results)
- The current site, observed directly on 2026-12-09: `https://englishprofile.org/` returns a page titled "English Profile -" built on Bubble ("Bubble | No-code apps" on error pages). `https://www.englishprofile.org/wordlists/evp` and `https://www.englishprofile.org/terms-and-conditions` both return **HTTP 404**. — [englishprofile.org](https://englishprofile.org/)

### Inferences
- **Clearly prohibited (as a default, absent a license)**: scraping the EVP, storing its guidewords, levels or learner examples in a public repo, or showing them in the app. The data is Cambridge's, and its learner examples come from the proprietary Cambridge Learner Corpus.
- **Likely acceptable**: looking up individual words by hand to decide which sense to teach first, and stating in the project's own words that a sense is "typically learned later". A level label alone, if shown, should be credited ("EVP 참고"). Even that is unclear without the terms.
- Researchers do use EVP data. Bannò et al. say their *annotations* "will be made publicly available", which is different from releasing EVP itself. Academic use does not imply that redistribution is permitted.
- If sense-level CEFR is central, the realistic options are: (a) write to Cambridge/English Profile for permission; (b) approximate sense level from free signals (word-level CEFR from CEFR-J or Oxford 5000, sense rank from WordNet `tag_cnt`, and editorial judgment); or (c) use a licensed commercial API (see Gaps).

### Gaps
- The current EVP terms of use, access route and registration status could not be retrieved. The site was rebuilt and the old URLs return 404.
- A search snippet said the EVP terms bar promoting commercial materials as "English Profile informed" without written permission, but its original source could not be identified, so it is **unverified**.
- Whether EVP sense levels are available through the Cambridge Dictionaries API, and on what commercial terms, is unknown. The old `dictionary-api.cambridge.org/.../99-english-profile-levels` blog URL now redirects to dictionary.cambridge.org.

## 5. COCA / iWeb / BNC: corpus frequency and collocates, free-tier limits, license for derived data

### Takeaway
COCA and iWeb frequency data from wordfrequency.info is lemma-level, not sense-level. The free top-5,000 lists may be re-posted on the web only with clear credit to www.wordfrequency.info, and fuller lists are paid. The BNC licence covers research and language-product development but forbids giving the texts to third parties or publishing beyond fair-dealing extracts. Neither corpus gives sense frequencies.

### Cited Findings
- wordfrequency.info offers "free copies of the top 5,000 entries for each list" and samples of "every tenth entry". Paid data gives access to "four different datasets". — [wordfrequency.info](https://www.wordfrequency.info/)
- Re-posting rule for the free lists, verbatim: "You can now download the top 5,000 entries for each wordlist (each word #1-5,000, not just every tenth entry). If you re-post the list on the web, you must clearly indicate www.wordfrequency.info as the source of the data. Automated queries run every night to find copies of the data that do not follow these guidelines, and you will be forced to remove those copies from your web site." — [wordfrequency.info samples](https://www.wordfrequency.info/samples.asp)
- Content of the COCA lemma lists: frequency (raw and per million) across eight main genres (blogs, other web, TV/Movies, spoken, fiction, magazine, newspaper, academic), plus range ("what percentage of the nearly 500,000 texts have the lemma") and dispersion. Optional files cover 96 sub-genres, word forms, and about 220,000 unlemmatized forms. — [wordfrequency.info samples](https://www.wordfrequency.info/samples.asp)
- Prices on 2026-12-09: 20,000 words cost $135 (academic) or $225 (commercial). 60,000 words cost $195 or $295. "the price is higher for large multinational companies or for large government agencies". — [wordfrequency.info purchase](https://www.wordfrequency.info/purchase.asp)
- None of the datasets is described as giving frequency by word sense. The levels offered are lemma, POS, genre, sub-genre and word form. — [wordfrequency.info](https://www.wordfrequency.info/)
- **BNC User Licence**: the licence is granted "for the purposes of linguistic research and/or the development of language products" and is "non-exclusive, non-transferable" (cl. 2(a)). The licensee "must not, except as herein provided, copy, publish or otherwise give to any third party" (cl. 2(c)). The licensee "may not publish in print or electronic form or exploit commercially in any form whatsoever", subject to extracts allowed under fair dealing (cl. 2(f)). No rights are granted to "use all or any part of the BNC Texts in commercial products or services" beyond fair dealing (cl. 2(g)). The term is "a period of Ten years from the date hereof", renewable annually (cl. 4). — [BNC User Licence](http://www.natcorp.ox.ac.uk/docs/licence.html)
- The english-corpora.org (COCA web interface) limits page returned HTTP 403 behind Cloudflare on 2026-12-09. — [english-corpora.org limits](https://www.english-corpora.org/limits.asp)

### Inferences
- **Allowed**: using a COCA top-5,000 rank or frequency band per word, even in the public repo, if "Source: www.wordfrequency.info (COCA)" is shown clearly wherever the list is re-posted. The repo's README or the data-file header plus an in-app credit page should meet "clearly indicate".
- **Not available free**: sense-level frequency, collocates and KWIC concordance lines in bulk. Copying collocate tables or concordance lines from the english-corpora.org interface into the repo is likely outside its terms (not verified, see Gaps). Use the interface for manual checks, such as which sense dominates in the concordance for a word, and write your own examples.
- BNC: hand-checking concordances under a licence to build your own judgments is fine. Publishing BNC sentences as app examples beyond short fair-dealing extracts is not. The licence text fetched here does not address derived frequency lists.

### Gaps
- The query limits and usage terms of english-corpora.org (free registered user vs premium), including how many KWIC lines or collocates may be published, could not be read (403).
- No terms page was found for derived data from iWeb or COCA beyond the re-post rule above.
- How the BNC licence treats derived frequency lists was not covered in the fetched text, and the current BNC distribution route (Oxford Text Archive) was not verified in this session.

## 6. OED: sense history, first-attestation dates, access and quoting limits

### Takeaway
The OED is a subscription product of Oxford University Press with proprietary content. The subscriber terms could not be read on 2026-12-09 because the terms URL redirected to the home page. Use it, through a library subscription, only to check facts such as a sense's first attestation or sense history. Do not copy definitions, quotations or dates in bulk into the public repo.

### Cited Findings
- On 2026-12-09, `https://www.oed.com/information/terms-and-conditions/` redirected to the OED home page. The footer links "AI terms of use" and "Legal notice" and shows "Copyright © 2026 Oxford University Press". — [oed.com](https://www.oed.com/)
- OUP runs an **OED Researcher API** under a "Non-Commercial Research API Terms and Conditions" licence. Per a search summary, use "is limited to the purposes set out in the agreement". The page returned 404 when fetched directly. — [OUP Languages: OED Researcher API terms](https://languages.oup.com/?p=1703); [OED Researcher API](https://languages.oup.com/oed)
- A university library guide (ECUAD) lists OED's text-and-data-mining permission as "No". This is a secondary summary. — [ECUAD Library: Oxford English Dictionary](https://guides.ecuad.ca/az/oxford-english-dictionary)
- Etymonline names the OED among its core sources. — [Wikipedia: Online Etymology Dictionary](https://en.wikipedia.org/wiki/Online_Etymology_Dictionary)

### Inferences
- **Clearly not allowed without a licence**: scraping, systematic downloading, or republishing OED definitions or quotation evidence in a public repo.
- **Reasonable**: checking a fact (for example "this sense is first recorded in the 14th century") and restating it in your own words with a citation such as "OED Online, s.v. *word*, n., sense X, accessed YYYY-MM-DD". Single dates are facts. The OED's quotation paragraphs are copyrighted compilations.
- The Researcher API is non-commercial *research* access and is not designed for powering a public app. A free educational app would still need explicit OUP permission to display API-derived content.

### Gaps
- The exact OED subscriber terms on quoting and copying limits, the "AI terms of use", and the full Researcher API terms could not be read.

## 7. Other options: Oxford 3000/5000, CEFR-J, Octanove / Open Language Profiles, NGSL/NAWL, SUBTLEX, OntoNotes, 한국어기초사전

### Takeaway
For word-level difficulty, the CEFR-J Wordlist with the Octanove C1/C2 list is the cleanest choice for a public repo: free including commercial use, citation required, levels per word+POS. Octanove's C1/C2 list is CC BY-SA 4.0. Oxford 3000/5000 has authoritative word-level CEFR but no reuse license was found. NGSL is "Creative Commons, including commercial use", but the version was not confirmed. SUBTLEX-US is freely downloadable with no stated license. OntoNotes has sense tags but sits under an LDC agreement. KRDICT (CC BY-SA, version to confirm) is Korean→English, so it helps Korean wording more than English sense lists.

### Cited Findings
**Oxford 3000 / 5000 (OUP)**
- "The Oxford 3000 is a list of the 3,000 core words … chosen based on their frequency in the Oxford English Corpus and relevance to learners of English. Every word is aligned to the CEFR … at A1-B2 level." The Oxford 5000 "includes an additional 2,000 words … at B2-C1 level". Users can "browse the words, search for a word, filter the list, and download them". "The CEFR level is shown beside each word". "Every definition in the Oxford Advanced Learner's Dictionary is written using words from the Oxford 3000". — [Oxford Learner's Dictionaries: Oxford 3000 and 5000](https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000)
- The same page notes that keywords have "far more to learn about them than the first meaning in the entry. Often these words have many meanings". The level is still given per word, not per meaning. — [Oxford Learner's Dictionaries: Oxford 3000 and 5000](https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000)
- `https://www.oxfordlearnersdictionaries.com/about/terms` returned 404 on 2026-12-09. No reuse license for the downloadable lists was found. — [oxfordlearnersdictionaries.com](https://www.oxfordlearnersdictionaries.com/about/terms)

**CEFR-J Wordlist (Tono Laboratory, TUFS)**
- Terms: "the list can be used for both research and commercial purposes with a proper acknowledgement of the source." "The copyright of this wordlist belongs to Tono Laboratory at TUFS." In Japanese: 「本語彙表を改変して別の語彙表を作ることはかまわないが、必ず本語彙表を適切に引用しなければならない。」 (derived lists allowed, but must cite). 「商用利用に関しては、監修などを行う場合には別途相談の上、必要な経費を請求する。」 (supervision or consulting for commercial use is charged separately). The list is free, with a no-liability disclaimer. — [CEFR-J download page](https://www.cefr-j.org/download.html)
- Citation format: "The CEFR-J Wordlist Version 1.6. Compiled by Yukio Tono, Tokyo University of Foreign Studies. Retrieved from [URL] on [date]." The current version is 1.6 (updated 2020-03-24). — [CEFR-J download page](https://www.cefr-j.org/download.html)
- Granularity is per headword + POS, **not per sense**: "All the words have part-of-speech information and corresponding CEFR levels". 「同一単語の異なる品詞は別項目になっており、異なるCEFRレベルを付与している。」 — [CEFR-J download page](https://www.cefr-j.org/download.html)

**Open Language Profiles / Octanove**
- The GitHub repo ships the CEFR-J Vocabulary Profile v1.5 (CSV), the **Octanove Vocabulary Profile C1/C2 v1.0** (CSV, "created by Octanove Labs") and the CEFR-J Grammar Profile (20180315). — [openlanguageprofiles/olp-en-cefrj](https://github.com/openlanguageprofiles/olp-en-cefrj)
- Terms, verbatim: "CEFR-J vocabulary and grammar profile datasets can be used for research and commercial purposes with no charge, provided that you cite the dataset properly. The copyright belongs to Tono Laboratory at TUFS". "The Octanove Vocabulary Profile for C1/C2 levels can be used under a Creative Commons Attribution-ShareAlike 4.0 International License." — [olp-en-cefrj README](https://github.com/openlanguageprofiles/olp-en-cefrj/blob/master/README.md)

**NGSL / NAWL (Browne, Culligan & Phillips)**
- The site says the lists are "Free under Creative Commons, including commercial use", that "Word lists released under Creative Commons", and that "The lists are free to use, including commercially". The FAQ says new lists use "the least restrictive Creative Commons License". Neither page names a CC version. — [newgeneralservicelist.com](https://www.newgeneralservicelist.com/); [NGSL FAQ](https://www.newgeneralservicelist.com/faqs-4)
- The FAQ gives an APA citation example for NGSL 1.2 (Browne, Culligan & Phillips, 2013). Each list page says how to cite it. Lists contain headwords and lemmas, with no sense information. "The only official website of the New General Service List Project is newgeneralservicelist.com." — [NGSL FAQ](https://www.newgeneralservicelist.com/faqs-4)
- NGSL has 2,809 words and updates West's 1953 General Service List. — [Wikipedia: New General Service List](https://en.wikipedia.org/wiki/New_General_Service_List)

**SUBTLEX-US (Brysbaert & New)**
- The frequencies are based on American film and TV subtitles, "51 million words in total". Two measures are given: SUBTLEX-WF (frequency per million) and SUBTLEX-CD (percentage of films containing the word). Files cover 60,384 words with frequency above 1, or all 74,286 words, as Excel or text. The page has no license statement. — [Ghent University: SUBTLEXus](https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus)

**OntoNotes Release 5.0 (LDC2013T19)**
- It includes word sense disambiguation for nouns and verbs, with some senses linked to an ontology. It has about 2.9 million words across English, Chinese and Arabic. The license is the "LDC User Agreement for Non-Members", and the fee is visible only after login. — [LDC catalog: OntoNotes 5.0](https://catalog.ldc.upenn.edu/LDC2013T19)

**한국어기초사전 (Basic Korean Dictionary, KRDICT, National Institute of Korean Language)**
- It launched 5 October 2016. Besides the monolingual Korean dictionary, it offers ten bilingual versions: English, Arabic, French, Indonesian, Japanese, Mongolian, Russian, Spanish, Thai and Vietnamese. — [Wikipedia: Basic Korean Dictionary](https://en.wikipedia.org/wiki/Basic_Korean_Dictionary)
- License (reported, with a version conflict): a Hugging Face derivative says it "follows the original copyright policy (cc-by-sa-2.0)" and links krdict's copyright page, but its metadata says `license: cc-by-sa-3.0`. It was built from `xls_20230601` and has 74,936 rows. — [HF: hac541309/basic_korean_dict](https://huggingface.co/datasets/hac541309/basic_korean_dict/blob/main/README.md). The official policy page `https://krdict.korean.go.kr/kboardPolicy/copyRightTermsInfo` returned 503 or no connection on 2026-12-09. The Korean-localized CC BY-SA 2.0 KR legal code is at [creativecommons.org/licenses/by-sa/2.0/kr](https://creativecommons.org/licenses/by-sa/2.0/kr/legalcode).
- Open API: a key is issued by email after applying. A developer blog reports a limit of 50,000 calls per day (secondary source). — [velog: 한국어기초사전 API 연동하기](https://velog.io/@joeun-01/Spring-Boot-한국어기초사전-API-연동하기)

### Inferences
- **Best free word-level CEFR for the public repo**: CEFR-J 1.5/1.6 for A1–B2 plus Octanove C1/C2. Cite "The CEFR-J Wordlist Version 1.6, compiled by Yukio Tono, TUFS, retrieved from cefr-j.org on [date]" and note "Octanove Vocabulary Profile C1/C2 1.0, Octanove Labs, CC BY-SA 4.0". The Octanove portion carries share-alike, so keep it in its own data file.
- CEFR-J gives one level per word+POS. That separates *aim* (n.) from *aim* (v.) but not the senses within a POS, which is the polysemy problem the project cares about.
- Oxford 3000/5000 is the most widely recognized word-level CEFR list, but with no license found, copying it into a public repo is **unclear**. Use it for manual cross-checking only.
- NGSL is likely redistributable with attribution, but confirm the CC version on the specific list's download page before committing it. CC BY-SA would make derived lists share-alike.
- SUBTLEX-US is a good modern frequency signal for spoken-style English that teens meet in media. It is word-form level only. With no license stated, cite Brysbaert & New (2009) and avoid redistributing the raw file. Storing just a derived rank or band is lower risk.
- OntoNotes is the most serious sense-tagged corpus, but an LDC agreement for non-members bars publishing data in a public repo. It is not practical here.
- KRDICT is organized by **Korean** headwords with English equivalents. It is useful for checking natural Korean wording and finding Korean words for a sense, not as an English sense inventory. Any content reused from it would carry CC BY-SA (version to confirm) with attribution to 국립국어원 한국어기초사전.

### Gaps
- No license or terms were found for Oxford 3000/5000 downloads or the Oxford Learner's Dictionaries site.
- The CC license version of NGSL/NAWL was not confirmed on the official site.
- The official krdict copyright page (CC BY-SA 2.0 vs 3.0) and the API limits could not be read directly.
- The SUBTLEX-US license or terms of use are not stated on the download page.
- The OntoNotes fee and the specific redistribution clauses are behind LDC login and licensing pages.
- Whether Oxford Learner's Dictionary entries mark CEFR per *sense* (beyond the word list) was not verified.

## 8. Which sources give sense-level difficulty or frequency (the key need)?

### Takeaway
Only three sources reviewed give anything *per sense*. The EVP has sense-level CEFR but is proprietary and its terms are unclear. WordNet `tag_cnt`/cntlist has sense-level frequency, is free, and is old and coarse. OntoNotes has a sense-tagged corpus under an LDC licence. Every freely redistributable difficulty or frequency list (CEFR-J/Octanove, NGSL, COCA top-5,000, SUBTLEX) works at the word or word+POS level. A public app will most likely have to combine free word-level signals, WordNet sense ranks and editorial judgment, and check the EVP by hand.

### Cited Findings
- EVP: per-sense guideword + CEFR level. Example: *aim* (v.) spans A2, B2, C1 and C2 by sense. 15,671 entries for 6,747 words (British English). — [Bannò et al. 2025](https://aclanthology.org/2025.bea-1.45)
- WordNet: senses numbered by SemCor tag frequency, with `tag_cnt` per sense in `index.sense` and cntlist. Frozen since 2001: "should not be construed as an accurate indicator of frequency of use". — [WordNet 3.0 docs (cntlist.5, wndb.5, senseidx.5)](https://wordnetcode.princeton.edu/3.0/WordNet-3.0.tar.gz)
- OntoNotes 5.0: noun and verb word-sense annotation, LDC User Agreement. — [LDC2013T19](https://catalog.ldc.upenn.edu/LDC2013T19)
- CEFR-J: per word+POS, not per sense. — [CEFR-J download page](https://www.cefr-j.org/download.html)
- Oxford 3000/5000: CEFR "shown beside each word". — [Oxford 3000 and 5000](https://www.oxfordlearnersdictionaries.com/about/wordlists/oxford3000-5000)
- COCA (wordfrequency.info): lemma/POS/genre frequency, no word-sense frequency. — [wordfrequency.info](https://www.wordfrequency.info/)
- Wiktionary (kaikki): senses, examples and etymology, with no frequency or level fields listed in the schema. — [wiktextract README](https://github.com/tatuylonen/wiktextract/blob/master/README.md)

### Inferences
- A defensible, license-clean pipeline for the public repo:
  1. Sense inventory from Wiktionary/kaikki (CC BY-SA, attributed), checked against OEWN (CC BY 4.0).
  2. Word-level difficulty from CEFR-J (+ Octanove C1/C2) and a COCA top-5,000 or SUBTLEX band, credited.
  3. Sense prominence estimated from WordNet sense number and `tag_cnt`, treated as a weak prior.
  4. Sense-level difficulty judged editorially, informed by manual EVP and OED lookups that are never copied.
  5. Etymology written in the project's own words, cross-checked between Wiktionary and Etymonline.
  6. Korean core-meaning sentences written originally. Keep any sentence that paraphrases a Wiktionary gloss in the CC BY-SA file.
- A simple attribution block for the app's credits page and the repo README:
  - "Wiktionary (en.wiktionary.org), CC BY-SA 4.0, via kaikki.org/wiktextract (Ylonen 2022)".
  - "WordNet 3.0 Copyright 2006 by Princeton University" with the license text.
  - "Open English WordNet (CC BY 4.0)".
  - "The CEFR-J Wordlist Version 1.6, Tono Lab, TUFS".
  - "Octanove Vocabulary Profile C1/C2 (CC BY-SA 4.0)".
  - "Frequency data: www.wordfrequency.info (COCA)".
  - "어원 참고: Online Etymology Dictionary".
- If the app's content becomes substantially Wiktionary-derived, the simplest compliant choice is to license the whole word-book data as CC BY-SA 4.0. That suits a free public educational app.

### Gaps
- No free, redistributable **sense-level CEFR** resource was found. If one exists (for example a CC-licensed EVP alternative, or a sense-level CEFR annotation released by the Bannò et al. paper), it was not identified in this session.
- No free, current (post-2001) **sense-frequency** resource for English was verified in this session. Candidates for follow-up: larger sense-tagged corpora such as those in the Raganato et al. WSD framework or UFSAC, and their licenses.
