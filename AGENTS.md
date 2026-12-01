# Working on Space Primer

Write for military astronautics faculty who know the engineering and want broader familiarity with military space, civil programs, and industry. Help the reader recognize a name and connect it to an organization, product, mission, customer, policy, or dated event.

## Editorial scope

- Follow [the approved contents plan](planning/contents.md). Give prominent players room for substantive profiles and cover smaller players with sourced entries. Maintain global coverage, with particular attention to the United States and China.
- Keep equations, sizing, design trades, subsystem tutorials, and student exercises in the separate engineering text. Preserve the dedicated cislunar part and its coverage of national security, policy, and international cooperation.
- Name the sponsor, buyer, manufacturer, operator, service provider, regulator, and end user wherever a distinction matters. Attribute judgments, program forecasts, and company-reported figures.
- Give time-sensitive claims an observation date. Distinguish contract award, hardware delivery, launch, commissioning, operational acceptance, and service to customers. Check name changes against the issuer and explain their significance on first use.
- Use public primary sources for mission status and institutional roles. Identify the author of an assessment. Do not infer a military user or operational authority from a satellite’s orbital location or public name.

## Acronyms, aliases, and product names

- Write each chapter and reader-facing appendix for a reader arriving directly from search. At the first substantive use, give the full name and short form together, then explain who operates, supplies or uses it and what it does. A first appearance in a table counts.
- Give every coverage record a stand-alone `Glossary definition` in `data/coverage.csv`. For each acronym or initialism, spell out the letters and give its role in plain language. Expand any less familiar acronym inside the full name. A milestone alone is insufficient.
- Identify former names and their successors explicitly. For a brand or model designation, identify the owner, product type and distinguishing feature. Give a documented name origin when relevant and avoid guessing an expansion from capitalization. Check names against issuer publications, record the evidence keys, and flag any unresolved origin for faculty review.
- Review entries under both the full name and the short form in HTML and PDF. A reader looking up SpOC should learn that it meant Space Operations Command and why current records say Combat Forces Command.

## Files and checks

- Edit the chapter or appendix in Markdown. Put source records in `data/sources.json`, and use stable keys in both chapter citations and the register. Preserve the historical number columns. Keep the edition cutoff when making a local correction unless the requested change advances the edition.
- Keep the original sample and dated faculty review copies as snapshots. New builds go in `build/`. Keep links and source records with the claims they support.
- Run `python tools/primer.py check`. For substantial changes to headings, tables, or pagination, build a Word or PDF copy and inspect it. Report the checks actually run and any claim needing faculty review.
