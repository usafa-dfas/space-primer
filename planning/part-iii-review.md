# Part III development and review

## Delivered scope

Part III adds the four chapters in the approved contents plan, drafted, built, checked and published in sequence:

- Chapter 10: spacecraft manufacturers and platform portfolios, including large U.S./European/Chinese suppliers, other national manufacturers, constellation production, specialist platforms and nanosatellites.
- Chapter 11: communications antennas/processors, optical/infrared/radar and microwave instruments, navigation and clocks, science instruments, robotics and human support.
- Chapter 12: solar/battery and radioisotope/nuclear power, chemical/electric propulsion, thermal control, pointing/mechanisms, computing/radiation tolerance, software and autonomy.
- Chapter 13: CubeSat/deployer and launch interfaces, CCSDS, ECSS, ISO and NASA standards, docking/servicing, production/test evidence, readiness and flight heritage.

Every chapter includes overview, comparison, named profiles and summary. Chapter numbering follows the approved plan. The orbit, spectrum and faculty-discussion appendices were reviewed with each chapter; additions connect the new industrial, instrument and interface discussions. The generated name index now draws on 510 records, with 356 cited source keys across the manuscript. Existing cutoff (December 1, 2026), source keys, historical columns, archives and build commands are preserved.

## Evidence limits and editorial choices

Fresh retrieval attempts for Lockheed Martin's platform information, ESA's Spacebus Neo information and CCSDS returned proxy HTTP 403. New catalog records contain publisher titles, issuer URLs and provenance stating that fresh retrieval is pending. The local checker resolves citations and validates URL syntax; it does not establish the contents of inaccessible pages. This limitation continues the evidence review documented in `survey-rewrite-review.md`.

The new chapters emphasize established product lineages and demonstrated mission applications. They avoid an unverified current ownership assertion for the 1300 platform and do not convert advertised production capacity into deliveries, qualification into service, or a family name into heritage for every variant. Review priorities when issuer access is available are product-page locations, current corporate branding, specific platform configurations, and standard revisions. The 1300 source preserves historical Maxar identity; that discussion does not assert the supplier's current brand or ownership. Navigation's pre-existing supplied 2026 claims retain their earlier evidence limitations.

## Verification

Each chapter's combined HTML/PDF build passed the manuscript and site checks under `/space-primer/` before its publication push. PDF inspections covered the new comparison tables and their continuation headers. Seven existing regression tests passed. Browser inspection verified all four new chapter pages, overview/summary structure, term legend, index destinations, desktop and 390-pixel mobile layout, and searches for LM 2100, NIRSpec, MMRTG, CCSDS, WGS and SpOC. The download matched the generated PDF bytes.

The final clean checkout passed manuscript checks, all seven existing regression tests, both builds and the project-subpath check after the coverage edits: 19 HTML pages, 39 linked paths and 199 search entries. Word/PDF verification found 510 glossary bookmarks and 2,879 directed glossary links, with the expected affiliation colors. The final print review shortened Chapter 10’s summary to remove an orphaned two-line continuation page; that pagination edit is rebuilt and checked before the final publication. Final page count and deployment confirmation are reported after publication. Generated files stay in ignored build directories and the publication branch; repository visibility remains public.
