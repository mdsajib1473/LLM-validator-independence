# Venue study: BlockSys 2027

Compiled 2026-12-02. Findings are written in our own words; titles of published papers are given as metadata only.

## 1. Template package (blocksys2027_templates.zip)

Unpacked unchanged into templates/blocksys (the zip itself was not modified). Contents:

- Instructions+for+Authors+PDF.pdf (Springer instructions for LNCS, CCIS, IFIP AICT, LNICST, LNBIP proceedings)
- LaTeX2e+Proceedings+Template+ZIP.zip, unpacked to templates/blocksys/latex: llncs.cls, splncs04.bst, samplepaper.tex, samplepaper.pdf, llncsdoc.pdf, fig1.eps, history.txt, readme.txt, DescriptionTexts.txt
- Microsoft+Word+Proceedings+Template+ZIP.zip, unpacked to templates/blocksys/word: splnproc2510.docm, splnproc2510_mac.docm, Quick Start.pdf, SPLNPROC Technical Instructions.pdf

Facts from the package:

- LNCS class: llncs.cls version 2.25, dated 2026-09-03. Word template version splnproc2510 (submit Word as docx, never docm).
- Page length: Springer describes full papers as 12 to 15 or more pages and short papers as 6 to 11; papers under 4 pages go to back matter. The venue limit (14 pages) comes from the CFP, not the package.
- Anonymization or double blind: nothing in the package. The instructions assume named authors throughout.
- Author block: full given name before surname, affiliations via \inst, ORCID in superscript next to each name (encouraged), \authorrunning with "et al." for more than two authors. Exactly one corresponding author, marked in the header (envelope symbol in LaTeX via bbding), with a mandatory email; all author emails strongly recommended. Only real human authors may be listed; author list cannot change after delivery to Springer.
- Keywords: \keywords{} with entries separated by \and, after the abstract.
- References: splncs04 BibTeX style, numbered citations in square brackets (alphabetical order preferred), DOIs strongly encouraged, Latin alphabet only, more than six authors shortened to et al.
- Formatting rules worth noting: headings capitalized, only two numbered heading levels, table captions above tables, figure captions below, no color in text, tables or equations, editable tables and equations (not images), vector figures, minimum 6 pt lettering in figures, equations numbered consecutively without section counters, no footnotes in the abstract, appendix placed before references.
- Accessibility: alt text is now required for figures; LaTeX authors can add it with a \Description command inside the figure environment.
- Mandatory statement: a "Disclosure of Interests" paragraph (third-level heading, 9 pt) after the optional acknowledgments, declaring competing interests or stating there are none.
- AI use: the instructions point to Springer Nature's AI policy page by link; the policy text itself is not in the package.
- Camera-ready checklist: final sources (with bib or bbl, images, alt-text spreadsheet if applicable), a matching final PDF, a license-to-publish form signed by hand by the corresponding author (digital signatures not accepted), a short running head if needed, and notes on how author names should appear.

## 2. Call for papers

Sources: https://easychair.org/cfp/blocksys-2027, https://blocksys.info/2027/, https://blocksys.info/2027/call-for-papers/ (fetched 2026-12-02).

- Full name: 9th International Conference on Blockchain, Artificial Intelligence, and Trustworthy Systems. Foshan, China, 9 to 11 April 2027.
- Page limit: at most 14 pages in one-column Springer LNCS format, appendix included (conference site). Whether references count is not stated; plan for 14 pages including references.
- Template: LNCS; the conference site links the same template zip.
- Publication: Springer CCIS (indexed by EI Compendex, Scopus, DBLP and others per the site). Distinguished papers may be invited to journal special issues.
- Review: single-blind (conference site). Number of reviewers not stated. Submission as PDF through EasyChair.
- Dates (AoE): Round 1 submission 30 Nov 2026 (already passed), notification 31 Dec 2026; Round 2 submission 31 Jan 2027, notification 15 Mar 2027; camera-ready 27 Mar 2027. EasyChair lists only 31 Jan 2027.
- Topics: blockchain (protocols, smart contracts and dApps, DeFi, interoperability, identity, supply chain), AI (machine learning, LLMs, agentic and embodied AI, ethics, explainability), trustworthy systems (reliability, robustness, privacy, risk, compliance), and cross-disciplinary work at their intersection, including case studies. Our topic (LLM validators, quorum reliability) sits squarely in the intersection.
- Originality: no simultaneous submission elsewhere.
- Not stated anywhere: anonymization rules (beyond single-blind), preprint or arXiv policy, AI-use disclosure, code or data availability, artifact evaluation, short papers or posters. Registration rules live on a separate page not reviewed here.

## 3. Published BlockSys 2025 papers

Source: Crossref metadata for the three BlockSys 2025 CCIS books (Parts I, II, III; book DOIs 10.1007/978-981-95-3477-7, 10.1007/978-981-95-3483-8, 10.1007/978-981-95-3480-7). Mapping of Parts I to III to CCIS 2637 to 2639 is inferred from order and not confirmed by the metadata. Springer Link pages (and DBLP) refused automated access from this machine, and Springer Link is blocked in the in-app browser by site permissions, so chapter previews, section headings and figure or table counts could not be seen. Crossref returned no abstracts. Paper types below are therefore judged from titles only and marked as such.

Volume facts:

- 110 chapters: Part I 36 (blockchain security, consensus, storage, applications), Part II 38 (mostly AI and ML: vision, medical imaging, recommendation, federated learning, a few NLP), Part III 36 (smart contract security, trustworthy systems, mixed AI applications).
- Length: median 14 pages, mean 13.8, range 7 to 20. 103 of 110 are 12 pages or longer; 34 of 110 exceed 14 printed pages (printed page ranges include Springer's front matter formatting, so a 14-page submission can print slightly longer).
- Author counts: 1 to 10, typically 3 to 6.
- Type mix by title: new methods or systems dominate (roughly 85 percent). Surveys or reviews about 7 (for example sandwich attack defenses, oracles and consensus frontiers, sharding, generative AI trustworthiness, medical vision models). Empirical or measurement studies about 9 (about 8 percent): Bitcoin mixing transactions, cross-chain bridge dApp defects, darknet Bitcoin trading, blockchain adoption in Germany, Tornado Cash anonymity, cryptographic algorithm cost in WebAssembly contracts, code summarization datasets, test code summarization, ECG benchmark revisit. No title signals a negative-result paper.

The eight papers closest to ours (type judged from title; section headings, figures and tables not visible; full text appears to be behind Springer's paywall but access status could not be verified):

| # | Title | Authors | Pages | Type (from title) | Why close |
|---|---|---|---|---|---|
| 1 | A Dynamic Swarm Reputation-Driven Consensus Mechanism for Trustworthy Embodied Intelligent Collaboration (Part III, ch. 36) | 5 | 13 (pp. 492 to 504) | new method | AI agents plus consensus and reputation |
| 2 | Blockchain Beyond Limits: New Frontiers in Oracles, Scalability and Consensus (Part I, ch. 12) | 4 | 14 | survey | oracles and consensus |
| 3 | DR-DPoS: A Fair Delegated Proof-of-Stake Consensus Algorithm Based on Dynamic Reputation Authorization (Part I, ch. 10) | 6 | 15 | new method | validator selection and voting |
| 4 | USCSafe: Identifying Permission Vulnerabilities in Upgradeable Smart Contracts (Part III, ch. 5) | 3 | 18 | method or tool, likely with measurement | smart contract trustworthiness |
| 5 | Investigating Tornado Cash: Empirical Insights Into Mixing Service Anonymity (Part III, ch. 9) | 6 | 15 | measurement | empirical study in the blockchain track |
| 6 | Definition and Analysis of Defects in Cross-Chain Bridge Decentralized Applications (Part I, ch. 13) | 5 | 15 | empirical characterization | defect measurement, trust in dApps |
| 7 | A Spam Detection Model With Federated Learning and Large Language Model (Part III, ch. 10) | 4 | 15 | new method | NLP with LLMs |
| 8 | A New Timely Dataset for Chinese Rumor Detection: Automatic Generation via SOTA Large Language Models (Part II, ch. 27) | 4 | 14 | dataset | NLP with LLMs |

Close alternates: An Empirical Study of Test Code Summarization (Part II, ch. 24, 15 pages, empirical NLP); A Survey on Trustworthy Systems in ChatGPT-Like Large-Scale Generative AI Models (Part III, ch. 18, 12 pages); The Impact of Cryptographic Algorithm Performance on Smart Contracts in WebAssembly (Part III, ch. 7, 12 pages, measurement).

Reference counts from Crossref, where available: 12 to 68 per paper, typically 20 to 35.

What this says about fit: no 2025 paper combines LLMs with blockchain validation or oracles, so the topic is new for the venue. Measurement papers exist but are a small minority, and they are framed as "investigating" or "analysis of" a real system. A paper that reports partial failure of its own sizing rules would be unusual here, so the framing should lead with the measurement and the practical sizing guidance, and present the failed and recalibrated rules as part of an honest confirmation process.

## 4. Recommended skeleton (14 one-column LNCS pages, references included)

| Section | Pages | Content |
|---|---|---|
| Title, authors, abstract, keywords | 0.6 | about 200-word abstract, 4 to 6 keywords |
| 1 Introduction | 1.4 | problem, independence assumption, gap, contributions, roadmap |
| 2 Background and Related Work | 1.3 | AI and LLM oracles; quorum and BFT voting assumptions; correlated errors and ensemble diversity; Bangla NLI |
| 3 System and Threat Model | 1.0 | committee, commit-reveal, outcomes, adversary f, quorum q, metric |
| 4 Study Design | 1.8 | builds and runtimes (Table 1), tasks and item sets, pre-registration and frozen files, compositions and grid |
| 5 Results | 4.4 | 5.1 replica and runtime invariance; 5.2 error correlation across builds (Fig. 1 heat map); 5.3 quorum sizing rules and confirmation, including the Bangla failure and recalibration (Table 2); 5.4 risk-coverage and price of decentralization against a single model (Fig. 2, Table 3); 5.5 on-chain cost (Table 4) |
| 6 Discussion and Limitations | 1.2 | guidance for committee designers, exploratory versus confirmatory parts, limits |
| 7 Conclusion | 0.4 | contribution type, consequences, next steps |
| Disclosure of Interests, data availability | 0.2 | mandatory statement |
| References | 1.7 | 25 to 30 entries with DOIs |

Budget: about 4 tables and 2 to 3 figures, all grayscale-safe with alt text. Detailed grids, per-type tables and the full price table go to a public repository rather than an appendix, since the appendix counts toward the 14 pages.

## 5. Decisions needed from you

1. Deadline round: Round 1 has passed; Round 2 closes 31 Jan 2027 (the CFP pages disagree on rounds, so a short email to the organizers would settle it).
2. Anonymity: review is single-blind, so names and affiliations go on the submission. Confirm author list, order, the single corresponding author, and ORCIDs now, since the list is frozen after acceptance.
3. Preprint: the venue says nothing about arXiv. Decide whether to post a preprint before or after review (and check the Springer preprint policy for CCIS).
4. AI-use disclosure: the venue is silent; Springer's instructions link to its AI policy and allow only human authors. Decide how to describe AI assistance in coding, analysis and writing (typically a short statement in the methods or acknowledgments).
5. Code and data availability: not required. Decide whether to release the harness, run logs, item sets and contracts, and where (the data include XNLI, MNLI and SNLI derived items, so check their licenses).
6. Framing of the negative and exploratory results: whether the frozen R4 failure on Bangla, the exploratory recalibration and the second Bangla confirmation all go in the main text or partly to the repository.
7. Main track or a special track (the site lists special tracks; not reviewed here).
8. Competing interests and funding text for the mandatory disclosure statement.
