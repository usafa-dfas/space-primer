# Space Primer

A survey based on public sources covering space organizations, technologies, missions, services, and policy for military astronautics faculty. The reader knows astronautical engineering and wants to recognize the names in a briefing, understand who does what, and ask a better follow-up question.

The current edition contains Chapters 1–28, from **The current space landscape** through **Planetary exploration and space science**, including both chapters in Part VIII. Their evidence cutoff is **December 1, 2026**. The approved plan covers 42 chapters, including a dedicated cislunar and national security part. The remaining chapters are planned work.

## Start here

| To do this | Open this file |
|---|---|
| Read the exact faculty draft that preceded this repo | [December review PDF](review/2026-12-01/Space_Primer_Chapters_2_and_5.pdf) or [editable review copy](review/2026-12-01/Space_Primer_Chapters_2_and_5.docx) |
| Make a manuscript change | [Markdown chapters in reading order](chapters/) or [faculty discussion prompts](appendices/faculty-discussion.md) |
| Find the scope of the next chapter | [Approved contents and editorial plan](planning/contents.md) |
| Look up a publication or record an organization, mission, or system | [Source catalog](data/sources.json) and [coverage register](data/coverage.csv) |
| Review Part VIII scope and source limitations | [Part VIII review](planning/part-viii-review.md) |
| Review Part VII scope and source limitations | [Part VII review](planning/part-vii-review.md) |
| Review Part VI scope and source limitations | [Part VI review](planning/part-vi-review.md) |
| Review Part V scope and source limitations | [Part V review](planning/part-v-review.md) |
| Review Part IV scope and source limitations | [Part IV review](planning/part-iv-review.md) |
| Review Part III scope and source limitations | [Part III review](planning/part-iii-review.md) |
| See the navigation survey used as the comprehensive-rewrite benchmark | [Supplied survey](review/2026-12-02/navigation-survey-supplied.md) and [rewrite/evidence review](planning/survey-rewrite-review.md) |
| See the approved sample’s tone, depth, and format | [Sample PDF](sample/Space_Primer_Sample.pdf), [Word copy](sample/Space_Primer_Sample.docx), and [original sample sources](sample/Space_Primer_Sample_Source.zip) |
| See the authoring guidance Codex reads | [AGENTS.md](AGENTS.md) |

## Make a first change

Extract the ZIP, open the folder containing this README, and run the following from a terminal. The checkout already has an initial commit on the main branch. If you use a fresh GitHub clone, start from its root in the same way.

~~~sh
git status
git switch -c review/satcom
python tools/primer.py check
~~~

Python 3.9 or later runs the checker using the standard library. On Windows, use the Python launcher as in `py -3 tools/primer.py check` if your installation uses `py`. On macOS or Linux, use `python3` if needed. A reviewer can also read and edit the Markdown directly on GitHub.

Open this folder in Codex. For a first assignment, try the following prompt.

> In Chapter 5, audit the table of U.S. military communications families against its cited publications. Identify the operator or customer, supplier, and dated acquisition or service milestone wherever the evidence supports it. Preserve the December 1 cutoff. Update the corresponding coverage records for material changes. Run the checker and summarize the claims that still need faculty judgment.

Read the diff and open the sources behind significant changes. Faculty can review a branch or pull request. Word comments from a review copy can be applied to the Markdown on the same branch. The archived review files preserve the original pagination.

## Sources and the register

A chapter cites a stable catalog key as `[@NASAII]`. Multiple publications appear as `[@NASAII; @ESM]`. The build assigns display numbers in reading order and links each number to its publication. A chapter can move without invalidating a source key.

For a new publication, add an entry to `data/sources.json` with a unique key, a descriptive title naming the publisher, and a direct URL. Record the publication or observation date in the title where available and date the claim in the manuscript. Source records imported from the sample also retain its date label and evidence note.

The coverage register supplies the name and acronym index in both editions. Give every record a stand-alone **Glossary definition**. Spell out the short form, identify its role, and distinguish historical names and brands. Its **Evidence keys** field refers to the source catalog. Separate multiple keys with a vertical bar. Keep the older sample and December-draft source-number columns as a historical crosswalk. Those numbers refer to the corresponding archived document. For new records, fill the descriptive fields and evidence keys. The sample fields can remain empty. The checker verifies keys locally. An editor verifies the underlying claim against the publication.

Chapter terms link to individual glossary definitions in HTML and PDF. Orbit and spectrum terms link directly to the [orbit appendix](appendices/orbits.md) or [electromagnetic-spectrum appendix](appendices/electromagnetic-spectrum.md), using the register’s **Reference passage** field (`appendices/filename.md#explicit-section-id`). These concepts have one glossary entry containing both the full name and abbreviations. The sidebar legend identifies affiliations, and the print index includes the same key. The register’s **Affiliation** and **Mention variants** fields control this presentation. See [the authoring rules](AGENTS.md) for classification, system specifications, chapter overviews and summaries.

## Build a reading copy

Word export uses Pandoc. PDF export additionally uses LibreOffice. Install those applications for your platform and make Pandoc available in the terminal. The builder finds LibreOffice on PATH or in its usual Windows and macOS installation folders. Liberation Sans gives the closest font match to the supplied Word styles.

~~~sh
python tools/primer.py build
python tools/primer.py build --pdf
~~~

The first command writes `build/space-primer.md` and `build/space-primer.docx`. The second writes both files and `build/space-primer.pdf`. A Word-only build clears any previous generated PDF to avoid presenting a stale copy. New exports use flowing pagination suited to an expanding manuscript. The original December review copy remains available above. [Pandoc installation](https://pandoc.org/installing.html) · [LibreOffice downloads](https://www.libreoffice.org/download/download-libreoffice/)

To rebuild the web edition and its downloadable PDF, install Quarto and run `python tools/primer.py publish`. Run `python tools/check_site.py` with Poppler installed to verify the result. The reference-link regression checks run with `python -m unittest discover -s tests`. The site is generated in `build/web/`. GitHub Pages serves the contents of the `gh-pages` branch.

## Add a chapter

1. Take the chapter number and scope from the contents plan. Add a file such as `chapters/29-cislunar-landscape.md` with a first heading beginning `# Chapter 29. `. The build discovers chapters by filename and sorts them numerically. Files in `appendices/` follow alphabetically.
2. Develop the major players in prose, then use concise comparisons for the broader field. Add source keys and coverage records with the chapter. The cislunar part has separate chapters for the landscape, missions, infrastructure, national security, and governance.
3. Review all appendices alongside the chapter. Update orbit and spectrum examples, definitions, faculty prompts and coverage records affected by the new material. Keep the explicit reference section IDs stable.
4. Run the checker and review the rendered document when the change affects layout. The included GitHub workflow also runs the offline check on pushes and pull requests.

The edition date is in `edition.json`. Move the cutoff as an editorial decision when evidence has been refreshed. Each historical milestone keeps its own date.

## Put the checkout on GitHub

For faculty drafting, a private repository under the account or organization that will maintain the primer is a practical starting point. The archive includes one local commit and has no configured remote. With an authenticated GitHub CLI, run the following from the main branch. Replace OWNER with your account or organization name.

~~~sh
git switch main
gh repo create OWNER/space-primer --private --source=. --remote=origin --push
~~~

If the remote already exists and is empty, use `git remote add origin REMOTE_URL` followed by `git push -u origin main`. Once hosted, open a pull request for each chapter or source refresh so a reviewer can follow the prose and evidence together.
