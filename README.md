# Space Primer

A survey based on public sources covering space organizations, technologies, missions, services, and policy for military astronautics faculty. The reader knows astronautical engineering and wants to recognize the names in a briefing, understand who does what, and ask a better follow-up question.

The starting manuscript contains **Chapter 2, The organizations behind the names**, and **Chapter 5, Communications systems and operators**. Their evidence cutoff is **December 1, 2026**. The approved plan covers 42 chapters, including a dedicated cislunar and national security part. The remaining chapters are planned work.

## Start here

| To do this | Open this file |
|---|---|
| Read the exact faculty draft that preceded this repo | [December review PDF](review/2026-12-01/Space_Primer_Chapters_2_and_5.pdf) or [editable review copy](review/2026-12-01/Space_Primer_Chapters_2_and_5.docx) |
| Make a manuscript change | [Chapter 2](chapters/02-organizations.md), [Chapter 5](chapters/05-communications.md), or [faculty discussion prompts](appendices/faculty-discussion.md) |
| Find the scope of the next chapter | [Approved contents and editorial plan](planning/contents.md) |
| Look up a publication or record an organization, mission, or system | [Source catalog](data/sources.json) and [coverage register](data/coverage.csv) |
| See the approved sample’s tone, depth, and format | [Sample PDF](sample/Space_Primer_Sample.pdf), [Word copy](sample/Space_Primer_Sample.docx), and [original sample sources](sample/Space_Primer_Sample_Source.zip) |
| See the authoring guidance Codex reads | [AGENTS.md](AGENTS.md) |

## Make a first change

Start from the repository root.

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

The coverage register starts with **127 records**. Its **Evidence keys** field refers to the source catalog. Separate multiple keys with a vertical bar. Keep the older sample and December-draft source-number columns as a historical crosswalk. Those numbers refer to the corresponding archived document. For new records, fill the descriptive fields and evidence keys. The sample fields can remain empty. The checker verifies keys locally. An editor verifies the underlying claim against the publication.

## Build a reading copy

Word export uses Pandoc. PDF export additionally uses LibreOffice. Install those applications for your platform and make Pandoc available in the terminal. The builder finds LibreOffice on PATH or in its usual Windows and macOS installation folders. Liberation Sans gives the closest font match to the supplied Word styles.

~~~sh
python tools/primer.py build
python tools/primer.py build --pdf
~~~

The first command writes `build/space-primer.md` and `build/space-primer.docx` for faculty review. The second writes the print manuscript, Word file, and `build/space-primer.pdf`. The PDF is US Letter with a contents page and numbered pages. A Word-only build clears any previous generated PDF to avoid presenting a stale copy. The original December review copy remains available above. [Pandoc installation](https://pandoc.org/installing.html) · [LibreOffice downloads](https://www.libreoffice.org/download/download-libreoffice/)

## Build and preview the published editions

Install Quarto, Pandoc, and LibreOffice Writer, and put them on PATH. GitHub Actions uses Quarto 1.8.27. Install Poppler (`pdfinfo` and `pdftotext`) to run the publication checks. [Quarto downloads](https://quarto.org/docs/download/)

~~~sh
python tools/primer.py publish
python tools/check_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory build
~~~

Open `/web/` on the local server at port 8000. The generated site is in `build/web/`, with the printable PDF at `space-primer.pdf` relative to the site root. The checker serves the site on an ephemeral port under `/space-primer/` and verifies internal links, section anchors, search entries, and the PDF download. It also checks paper size and pagination.

Both published editions use the same chapters, sources, and source numbering. The web edition adds full-text search and an alphabetical index using the coverage register's names, aliases, and documented milestones. Keep planning and research notes in `planning/`. List any draft-only manuscript sections under `publication_omit_sections` in `edition.json`.

## Add a chapter

1. Take the chapter number and scope from the contents plan. Add a file such as `chapters/29-cislunar-landscape.md` with a first heading beginning `# Chapter 29. `. The build discovers chapters by filename and sorts them numerically. Files in `appendices/` follow alphabetically.
2. Develop the major players in prose, then use concise comparisons for the broader field. Add source keys and coverage records with the chapter. The cislunar part has separate chapters for the landscape, missions, infrastructure, national security, and governance.
3. Run the checker and review the rendered editions when the change affects layout. Keep a published chapter's filename stable because its basename determines its URL. The GitHub workflow checks the manuscript and builds and verifies both editions on pushes and pull requests.

The edition date is in `edition.json`. Move the cutoff as an editorial decision when evidence has been refreshed. Each historical milestone keeps its own date.

## Publish to GitHub Pages

A repository administrator sets **Settings → Pages → Build and deployment → Source** to **GitHub Actions** once. Confirm that the current GitHub plan supports Pages for this repository and that the selected site visibility is appropriate for the intended audience. Repository visibility and Pages site access are separate settings. [GitHub Pages availability and access](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)

The workflow deploys successful default-branch builds. After enabling Pages, run **Build Space Primer** from the Actions tab on the default branch or push a change there. Find the deployed URL in **Settings → Pages** or on the workflow's `github-pages` deployment. The standard project URL is `https://usafa-dfas.github.io/space-primer/` when the organization uses the default Pages domain.
