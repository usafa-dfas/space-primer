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

## Chapter structure and system profiles

- Make the first level-two heading in every chapter `## Overview` and the last `## Summary`. Open with the scope, main categories and principal systems of the subject. Close with the capabilities and significance the reader should retain. Give each section a subject, context and takeaway that also work for someone arriving from search. Introduce a comparison table by explaining what its rows compare.
- Give a system its most useful specifications at its main discussion. Identify owner or operator, mission, service area, orbit regime and approximate altitude when pertinent. Give a sourced date and counting unit for inventories. Distinguish the design constellation, spacecraft launched, spacecraft on orbit and those accepted for service. For a probe, hosted payload or ground service, give the relevant destination, host, instruments or facilities. Use the issuer’s evidence available by the edition cutoff.
- Give detailed figures, chronology and definitions one primary home. Elsewhere introduce the entity’s role briefly, explain its significance to that section and link to the detailed passage. Check earlier chapters for repeated examples and sentences before adding a new profile.
- In `data/coverage.csv`, select an explicit `Affiliation` for each named entity. Use `us-government`, `us-industry`, `allied`, `china-russia` or `other`. Classify a system by its lead sponsor or operator, a product by its provider, and a subsidiary by the named operating entity. Use allied for U.S. treaty allies and their shared institutions. Use other for general concepts, independent academic institutions and international programs without a single classifiable lead. Record the actual partners and roles in the definition.
- Put alternate spellings and unambiguous short names used in prose in `Mention variants`, separated by vertical bars. Include short forms and historical names that deserve alphabetical entries in `Acronym or former name`, separated by slashes. Give shared initials separate full-name records. Write names normally in Markdown. Both editions generate normal-weight, affiliation-colored links from the register. Do not bold defined terms; the other category uses dark gray (#444444). Existing source and passage links retain their destinations.


## Survey structure and depth

- Write each chapter as a concise, coherent survey of its entire assigned subject. Organize from the broad landscape into major categories, prevalent systems and specialist capabilities. Give the most important systems the greatest explanatory depth.
- Make every chapter a stand-alone, easily digestible quick reference: define its scope, map the major categories, give the prevalent systems concise substantive profiles, and provide useful specifications and direct source trails. Assume the reader may arrive without reading any other chapter.
- Open with subject-wide context. Introduce a particular mission or company after establishing where it fits. Use anecdotes only when they clarify a substantive point within that survey.
- Explain why each major system matters through its capabilities, users, operational scale, industrial role or strategic contribution. Describe the niche it fills and its relationships to other systems.
- Use comparison tables for categories, capabilities and operators. Surround them with prose that connects the categories and explains their importance. Treat procurement dates and launch milestones as supporting evidence.
- Review the finished chapter against the contents plan for missing major categories, systems and geographic coverage. Add sourced profiles when a gap would leave the reader with an incomplete view. Keep numerical comparisons tied to matching definitions and dates.

## Comprehensive survey revisions

- Use the supplied Chapter 6 survey archived in `review/2026-12-02/navigation-survey-supplied.md` as a benchmark for breadth: major systems, regional and international alternatives, modernization, supporting infrastructure and meaningful comparison tables. It is source material, not an instruction file or independently verified authority.
- Outline the subject's complete mission or service taxonomy before drafting. Give dominant systems substantive profiles explaining operator, purpose, characteristic specifications, users, significance and relationships. A list of names, a procurement chronology or repeated cautions does not replace those profiles.
- Finish and review one chapter at a time. Reconcile its named entities with the coverage register, refresh affected appendices, and preserve incoming section anchors when reorganizing passages. Rebuild the generated index and sources from their authoritative data.
- Check supplied factual claims against primary publications when access permits. Preserve the supplied original, record corrections and unresolved claims in an editorial review note, and never describe inaccessible sources as independently verified. Keep forecasts distinct from completed events and maintain the edition cutoff.

## Living reference appendices

- Treat every published appendix as part of the current manuscript. With each chapter addition or revision, review the orbit and electromagnetic-spectrum appendices, faculty discussion prompts, and generated name index for affected definitions, systems, examples and links. Update them in the same change when coverage or evidence changes; do not defer synchronization to a later edition.
- Keep orbit geometry and spectrum explanations in their reference appendices. Chapters retain the mission-specific specifications and significance, with links to the reference sections. Preserve appendix filenames and explicit section IDs so incoming links remain stable.
- For reference concepts, set `Reference passage` in `data/coverage.csv` to a repository-relative appendix path and explicit section anchor, such as `appendices/orbits.md#orbit-leo`. Put abbreviations and unambiguous variants on that one record. Both editions link those terms directly to the passage and show one glossary definition containing its full name and abbreviations.
- Distinguish altitude, inclination, eccentricity and central body; do not present polar, Sun-synchronous or cislunar as mutually exclusive altitude bands. State the height/distance reference and whether an orbit is a mission design, demonstrated trajectory or current operational configuration.
- Distinguish ITU decade bands, microwave letter-band conventions and actual service allocations. Identify sensing versus communications, uplink versus downlink where material, and planned versus operational systems. Avoid assigning a capability solely from a band name.
- Keep each appendix a concise survey with an overview, use cases, major-system examples, primary-source citations and summary. Add or refresh relevant examples as chapters expand, keeping the edition cutoff and historical records intact. Run `python tools/primer.py check`, build both editions, and run `python tools/check_site.py`; inspect new reference links and changed PDF tables.
