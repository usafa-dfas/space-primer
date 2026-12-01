# Space Primer web edition development plan

## First release

Publish the two written chapters as a usable faculty reference at the existing project URL. A reader arriving with a name from a briefing should be able to find its explanation, inspect the cited publication, and download the same edition for a meeting.

The remote `main` inspected on December 1, 2026 points to `48ffbe5`. Its workflow runs the manuscript checker. The Quarto and PDF publishing changes are in the local working tree. A README appearing at the public URL is consistent with Pages serving the repository root. The live HTML and the repository's Pages source setting still need verification.

## Reader experience

Proposed desktop homepage:

~~~text
Space Primer                         Search names, acronyms, and chapters
─────────────────────────────────────────────────────────────────────────
Contents                   Space Primer
  Current edition          A reference for military astronautics faculty
  Chapter 2                Evidence cutoff · December 1, 2026
  Chapter 5                [Download printable PDF]
  Faculty discussion
  Name and acronym index   Written chapters
  Sources                  Chapter 2. The organizations behind the names
                           Chapter 5. Communications systems and operators

                           Browse the name and acronym index
~~~

Use Quarto Book's navigation and search. Give the landing page a short introduction, one prominent PDF button, and the written chapter titles. Use a light background, dark body text, and a restrained accent for links and section headings. Use tabular layouts where readers compare systems. Keep the reading column narrow enough to follow a long paragraph comfortably.

Chapter pages have book contents on the left, the passage in the center, and an “On this page” list of linkable headings on the right. On phones, collapse navigation into a menu, keep search accessible, and allow wide tables to scroll within the reading column. A copied section link should open directly at the cited passage.

The alphabetical index lists current names, acronyms, and former names. For example, a reader who searches for **SpOC** can open the Combat Forces Command discussion in Chapter 2 and follow its redesignation source. A reader looking up **WGS** can go directly to the Wideband Global SATCOM row in Chapter 5 and follow its numbered citations. The Sources page gives the corresponding publication titles. The PDF download includes those same numbers, a contents page, and numbered US Letter pages.

## Development sequence

| Milestone | Work | Acceptance check |
|---|---|---|
| 1. Deploy the current book | Submit the existing publishing changes in a pull request. Run the manuscript, HTML, and print checks. Confirm the intended site audience and have an administrator select **Settings → Pages → Source → GitHub Actions**. Merge after checks pass. The default-branch workflow uploads `build/web` and deploys that artifact. | The successful deployment points to the merged revision. At the existing Pages URL, the homepage shows the cutoff and written chapters. The PDF button downloads the edition from the same deployment. |
| 2. Test the live reading experience | Exercise search, the index, a direct chapter bookmark, a source link, and the PDF download under the repository subpath. Review desktop and phone layouts, keyboard navigation, table overflow, and focus visibility. | WGS reaches the Chapter 5 system row and SpOC reaches the Chapter 2 redesignation discussion. A reader can return to the contents and complete both lookups on a phone. The downloaded PDF has legible tables and page numbers. |
| 3. Refine the design with faculty | Give faculty the two lookup tasks and a print task without walking them through the interface. Use observed difficulties to prioritize changes to search placement, labels, table layout, or navigation. | A reviewer can find the explanation and its primary source, share the passage link, and print the current edition without instructions. |
| 4. Expand the manuscript | Follow the approved production sequence. A proposed next batch is Chapter 1 for current context and Chapter 3 for aliases and institutional language. Then extend the mission chapters and proceed through the planned industrial, national, cislunar, and policy coverage. Add chapters in Markdown and update the register and source catalog with each installment. | A new chapter appears in its planned numeric position in both editions. Existing chapter URLs still work. Its passages are searchable, its index links resolve, and both editions use the same citation numbers. |

Keep the launch edition's December 1, 2026 evidence cutoff until faculty approve an evidence refresh. Publish written material as it is reviewed. Keep the research queue and editorial plan under `planning/`. The approved scope and production order are recorded in [the contents plan](contents.md).
