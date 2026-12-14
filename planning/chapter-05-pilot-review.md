# Chapter 5 specification and verification pilot — December 14, 2026

## Purpose

This pilot tests two editorial improvements on one chapter before applying them across the manuscript:

1. Retrieve the cited publications and record, per source, whether each one supports its claim.
2. Give each major communications system its useful specifications at its main discussion: operator, builder, orbit, a dated fleet measure with its counting basis, and status.

The December 1, 2026 edition cutoff is unchanged. Every added fact is dated on or before the cutoff. The December 14 access date is recorded separately in `data/sources.json`.

## Changes

- **§5.1:** Shortened the orbit and latency explanation and linked to the orbit reference appendix.
- **§5.2:** Added a dated fleet table for Starlink, OneWeb, Amazon Leo, Telesat Lightspeed, O3b mPOWER and ViaSat-3. The table links to Chapter 19's population definitions (`#constellation-counts`). The four LEO rows share Eutelsat's July 2026 compilation date; later operator figures are dated separately.
- **§5.2 profiles:** Replaced generic caution sentences with sourced specifics: OneWeb altitude, planes and capacity; Amazon Leo's preview, terminal and launch contracts; the SES–Intelsat fleet at closing; and the ViaSat-3 launch and service sequence.
- **§5.3:** Added the 702X platform and payload, the 20-satellite first generation, and the September 13, 2026 launch. Attributed MEO trade-offs to Eutelsat.
- **§5.5:** Restructured the military table into orbit and service, builder and fleet, and status columns. Added the MUOS fleet (Lockheed Martin) and Boeing's WGS-11, WGS-12 and ESS work. Spelled out Space Systems Command so the ambiguous "SSC" resolves to the right glossary entry.
- **§5.7:** Added Iridium's architecture, the FCC's supplemental coverage from space (SCS) framework, AST SpaceMobile's coverage thresholds and Amazon's direct-to-device filing.
- **Summary:** Added dated scale anchors.
- **Sources:** Added `EUTLEO`, `EUTO3B`, `EUTGEN1`, `LMMUOS` and `IRNET`. Added a `verification` note to the 33 retrieval attempts (28 Chapter 5 sources plus the five new keys).
- **Register:** Updated 12 records. Added Leo Ultra and Supplemental coverage from space.
- **Faculty prompts:** Added one prompt on comparing mixed fleet-count bases.

## Verification results

The cloud environment allowed 20 publisher hosts for this review. Only pages that actually loaded and were read count as verified.

| Result | Keys |
|---|---|
| Retrieved; supports the cited statements | AMZ, AMZPRE, AST, BOE, EUT, FCC, NEX, S24, S26, SES, SESQ, VIA and the new EUTLEO, EUTO3B, EUTGEN1, LMMUOS, IRNET |
| Site refused automated access (content-delivery network or bot challenge) | AEHF, EPS, ESS, MUOS, PTSG, S49, WGS, WGSP (spaceforce.mil); IR, LM (Cloudflare); MDA, TELS (Telesat) |
| SEC EDGAR requires a declared contact address in the request | SX, SXDEF |
| Page renders by script; no text readable | S15 |
| Dead link (HTTP 404) | ONEWEBORB |
| Not attempted (host outside this review's allowlist) | The remaining 32 Chapter 5 keys, including ESA, CNSA, UK MOD, French MoD, Hisdesat, NATO NCIA, ISRO, RSCC, Space42, USCC, MIIT, NASA and ITU sources |

Of the 60 source keys Chapter 5 cited before this pilot, 28 were attempted and 12 confirmed. The chapter now cites 64 keys: five new verified keys were added, and the dead `ONEWEBORB` link was replaced in this chapter by `EUT` and `EUTGEN1`. No inaccessible source is described as verified.

## Claims for faculty review

1. **MUOS life-extension award.** The chapter keeps the existing statement, attributed to Space Systems Command, that Boeing received a June 2026 award for MUOS spacecraft 6 and 7. The SSC release could not be retrieved. Lockheed Martin built all five MUOS satellites, and its MUOS page describes preparing for the "Service Life Extension Phase 2 capture" in 2024–2025. Confirm the awardee and date against the SSC release.
2. **O3b mPOWER service start.** "Commercial service began in 2024" is retained, but neither retrieved SES page states it. Add an SES source or revise.
3. **Starlink service lines.** The 13.6 million figure for September 30, 2026 relies on SEC filings that could not be retrieved. Retrieval needs a requester contact address the project owner is willing to declare.
4. **Dead OneWeb link.** `ONEWEBORB` returns 404. It still supports the "648-spacecraft" design figure in Chapter 19 §19.2 and a faculty prompt. Eutelsat's registration document supports only "about 650." Replace the source or revise those passages.
5. **Unverified military rows.** The AEHF, ESS, PTS-G, EPS-R and WGS descriptions rest on unretrieved spaceforce.mil pages. No WGS or AEHF fleet counts were added, because no retrievable primary source gave them.
6. **Eutelsat as source for competitors.** The LEO comparison is Eutelsat's compilation of "company data," and the chapter attributes it that way. Eutelsat's commercial-service-start column (2022 for both Starlink and OneWeb) was deliberately not used.
7. **Iridium satellite count.** The retrieved network page gives altitude, cross-links and history, not a count. Chapter 19's "66 operating positions" still rests on `IR`, which could not be retrieved.
8. **Telesat and MDA Space.** The supplier relationship rests on the unretrieved `MDA` (Telesat) source.

## Observations for the wider rollout

- Government .mil pages, SEC filings and several corporate sites refuse automated requests from cloud addresses, even when the network allows the host. A browser-based or faculty manual check will still be needed for those.
- A dated comparison table carried most of the specification load with less prose than per-system profile lines would need. The pattern suits Chapters 6, 7, 19 and 22.
- Print pre-existing issue: glossary terms inside headings render in normal weight, so headings such as "5.2 Major broadband and geostationary operators" mix weights.

## Checks

`python tools/primer.py check` passed: 31 manuscript files, 655 cited sources, 900 coverage records. `python -m unittest discover -s tests` passed: 11 tests. `python tools/primer.py build --pdf` produced a 318-page PDF, previously 317. PDF pages 29–36 were inspected, including the new broadband table, the military table and its continuation header, and the direct-to-device table. Quarto is not installed in this environment, so the web edition and `tools/check_site.py` were not run.
