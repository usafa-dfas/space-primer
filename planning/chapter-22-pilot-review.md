# Chapter 22 specification and verification review — December 14, 2026

## Purpose

This review applies the method of the [Chapter 5 pilot](chapter-05-pilot-review.md) to U.S. national security space. It retrieves cited publications where the network and publishers allow, records a dated verification note per source, and adds dated institutional and program facts. The December 1, 2026 edition cutoff is unchanged. Every added fact is dated on or before the cutoff; the December 14 access date is recorded in `data/sources.json`.

## Changes

- **Overview:** States the three developments that define the portfolio at the cutoff: SDA's Tranche 1 launches, Golden Dome, and Executive Order 14369. Chapter 22 is now the home for dated U.S. program status; Chapter 8 keeps the worldwide mission concepts, and Chapters 5, 6 and 15 keep the communications, navigation and launch detail.
- **§22.1:** Adds the Space Force's establishment date and U.S. Space Command's status, size, area of responsibility and September 2025 headquarters announcement. Adds the portfolio-acquisition structure (PAEs, System Delta 80). The institution table now carries dated facts with citations.
- **§22.2:** Adds a missile-defense row and RMWT. Spells out every short form at its first appearance in the atlas table.
- **§22.3:** Replaces the communications paragraph with a short role map linked to Chapter 5's dated military table. Adds GAO's October 2026 findings on the OCX cancellation and M-code receivers, consistent with Chapter 6.
- **§22.4:** Adds a dated missile-warning layer table (DSP, SBIRS, Next Gen OPIR GEO and Polar, RMWT, PWSA Tracking Layer). Adds a new subsection with a new anchor, `#us-security-golden-dome`, covering Executive Order 14186, the Iron Dome to Golden Dome naming, P.L. 119-21 funding, SDA's July 2026 missile-defense awards and the limits of the public record. Space-domain awareness gains Space Fence's March 2020 acceptance and Executive Order 14369's VLEO-to-cislunar requirement.
- **§22.5:** Adds a PWSA tranche table (Tranches 0–4), Tranche 1 operations centers and vendors, the launch arrangements, and the NTS-3 results. Executive Order 14369's acquisition-reform priority replaces a generic transition paragraph.
- **§22.6–22.7:** Adds Executive Order 14369's allied-contribution priority and reconciliation-act funding as an example of funding outside annual appropriations.
- **Summary:** Adds dated anchors.
- **Section anchors:** All seven existing anchors are preserved.
- **Other chapters and appendices:**
  - Chapter 8 §8.4 links to the new layer table.
  - The orbit appendix gives PWSA Tranche 1's target altitude.
  - The spectrum appendix adds the PWSA Tracking Layer as an infrared missile-warning example.
  - The faculty prompts add a Golden Dome and tranche-count prompt.
- **Sources:** Adds 10 records: `SDAT1L1`, `SDAT1L3`, `SDAT1L4`, `SDAPAE`, `SDAIRON`, `EO14186`, `EO14369`, `NGMWT`, `ULASBIRS6` and `CRSUSSF`. Adds 30 verification notes.
- **Register:** Adds seven records (Golden Dome for America, Executive Order 14186, Executive Order 14369, Portfolio Acquisition Executive, System Delta 80, HBTSS, RMWT). Updates 12.

## Verification results

The cloud environment allowed 20 more publisher hosts for this review: defense agencies, GAO, CRS, the Federal Register, govinfo and four contractors.

| Result | Keys |
|---|---|
| Retrieved; supports the cited statements | NAVSURV09 (GAO), NAVSURV48 (L3Harris), NGA, S6, S10, S12, S13 (SDA), S42 (DARPA), SPACEFENCE, and S3 (CRS) |
| New records, retrieved and read | SDAT1L1, SDAT1L3, SDAT1L4, SDAPAE, SDAIRON, EO14186, EO14369 (via govinfo.gov), NGMWT, ULASBIRS6, CRSUSSF |
| Content-delivery network refused automated access (HTTP 403) | CFC, DIA, NRO, NSSLP3, S40 (AFRL), S50, S8, SPC, USSFORG, USSFPROGRAMS, plus the Chapter 5 attempts at AEHF, EPS, ESS, MUOS, PTSG, S49, WGS and WGSP |
| Not attempted (host outside the allowlist) | 25 keys, including GOES, JPSS, GPSMOD, NATO, commercial imagery firms, CONFERS, TRACSS and DAFBUDGET |

Chapter 22 cited 52 keys before this review and 9 of them are now confirmed. The revised chapter cites 58 keys, 20 of them verified. Five keys were dropped with the generic paragraphs they supported: HUG, IDIRECT, NASA-SE, S14 and S8.

Additional access limits:
- `defense.gov`, `comptroller.defense.gov` and `www.gao.gov` HTML returned HTTP 403; `files.gao.gov` worked.
- `congress.gov` product pages returned 403; its `crs_external_products` PDFs and HTML did not.
- `www.mda.mil` did not respond.
- `blueorigin.com` returned HTTP 429 (rate limited).
- The Federal Register redirected full-text requests to a bot check, so both executive orders were read from govinfo.gov, the Government Publishing Office's official edition.

## Claims for faculty review

1. **Combat Forces Command redesignation date.** "November 2025" comes from the existing register record and the unretrievable `CFC` page. Confirm with the command.
2. **Golden Dome name continuity.** The chapter documents the order's "Iron Dome for America" title, SDA's February 2025 notice using that name, and 2026 SDA and CRS documents using "Golden Dome for America." No retrieved source states the renaming in one sentence; an official statement of it would strengthen the record.
3. **Golden Dome cost and architecture.** No total cost or interceptor architecture is stated because none was retrieved from a primary source. Widely reported cost figures were deliberately not used.
4. **U.S. Space Command headquarters.** The chapter reports the September 2, 2025 announcement only. Check the move's status at the cutoff.
5. **Next Gen OPIR GEO launch.** Lockheed Martin's page (still current in December 2026) says the two satellites are "available for launch in 2026 and 2027." Whether the first launched before December 1, 2026 was not established; confirm with SSC or Lockheed Martin.
6. **Space Fence band.** The chapter and register retain "S-band." The retrieved Lockheed Martin page does not state the band.
7. **Tranche 1 second launch.** SDA's release list shows the first, third and fourth Tranche 1 launches; the second is implied by the counts (21, then 63, then 84). Its date and vendor were not retrieved.
8. **Unverified roles.** NRO's role description, STARCOM, AFRL's Oracle, CASR and the Commercial Space Strategy rest on sources the publishers' networks refused.
9. **Budget totals.** No Space Force budget figure is given. The DoD comptroller and the Air Force financial management site refused automated access.

## Observations

- SDA's site exposes a WordPress post API that gives dated titles for every release. That made it possible to place Tranche 1 milestones precisely and to show that no further launch was announced between October 10 and the cutoff.
- GAO PDFs and reports on `files.gao.gov`, CRS products on `congress.gov/crs_external_products`, govinfo.gov and SDA proved reliable primary sources from a cloud address. Most `*.spaceforce.mil`, `*.af.mil`, `defense.gov`, `nro.gov` and `dia.mil` pages did not. Future chapter reviews can lean on the reliable sources, with faculty confirming .mil-only facts manually.
- Expanding every short form at its first appearance in tables lengthens the atlas cells but keeps the chapter usable for a reader arriving from search.

## Checks

- `python tools/primer.py check` passed: 31 manuscript files, 665 cited sources, 907 coverage records.
- `python -m unittest discover -s tests` passed: 11 tests.
- `python tools/primer.py build --pdf` produced a 323-page PDF, previously 318. Chapter 22 now runs from page 140 to 148.
- Inspected the institution table, the expanded mission atlas, the missile-warning layer table and its continuation, the Golden Dome subsection and the tranche table (pages 141–146 of the final build).
- The web edition and `tools/check_site.py` were not run because Quarto is not installed in this environment.
