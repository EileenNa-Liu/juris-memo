# Juris Memo

Juris Memo takes a Canadian legal question and prepares a research memorandum with paragraph-level footnotes and a table of authorities. It uses the Codex CLI for public case discovery and drafts from a saved evidence packet. You can inspect or correct that packet and regenerate the memo without repeating the search.

## Start here

Install Python 3.9 or newer and the [Codex CLI](https://developers.openai.com/codex/cli/). Run `codex login` once. Set `CODEX_BIN` to the executable's full path if the shell cannot find it.

From this repository's folder, run:

```sh
python3 memo.py 'How does the SCC interpret public-interest weighing under Ontario’s anti-SLAPP law?' --limit 3
```

The report is saved to `private/memo.md` and the search record to `private/memo.evidence.json`. The file `private/memo.claims.json` maps each proposition to the excerpt used to support it. On macOS, run `open private` to see them in Finder. Add `--docx` with [Pandoc](https://pandoc.org/installing.html) installed to get Word footnotes. The Markdown file also works in editors that support Markdown footnotes.

## Review and reuse the evidence

1. Run with `--discovery-only` to save the packet before drafting.
2. Open the linked reasons. Check the case name, decision date, numbered paragraphs, and the subsequent history. Add missing authorities or correct the excerpts. See [the packet format](example-packet.json).
3. Run the same question with `--packet private/memo.evidence.json` to draft from your reviewed packet. `--facts-file private/facts.txt` adds de-identified facts at the drafting stage. The Codex model processes the question, evidence and facts supplied to it. Follow your practice's confidentiality rules before using it.

The default covers Ontario and the Supreme Court of Canada, with English prose and McGill-style case citations. Set `--jurisdiction`, `--language`, and `--style plain` when needed. The citation formatter supports modern neutral and CanLII case citations. Check journal or court requirements for parallel citations, historical reporters, statutes, short forms and local variations. It does not certify citation compliance. [McGill Guide](https://lawjournal.mcgill.ca/cite-guide/) · [Case citation examples](https://sheridancollege.libguides.com/mcgillstyle/cases)

The renderer rejects a pinpoint or excerpt absent from the packet. This checks internal consistency. A lawyer must still compare the packet to the published reasons, assess the cited legal proposition, check adverse authority, and verify court treatment through a citator. Discovery depends on what public search can surface and read. It reports coverage gaps and supports up to 20 decisions per run. The [CanLII API](https://github.com/canlii/API_documentation/blob/master/EN.md) provides metadata. This tool uses publicly indexed sources and accepts prepared packets for additional materials you are authorized to use.

## Adapt your fork

Tell Codex, Claude Code, or another coding assistant: “Set up this fork for my jurisdiction, language and citation preferences.” Follow [AGENTS.md](AGENTS.md) for the same setup by hand. Run `python3 -m unittest` for the offline checks.

## Credit and citation

Original project concept and research direction by [EileenNa-Liu](https://github.com/EileenNa-Liu).
If this project informs a paper, presentation, or derivative project, please cite the original.

> EileenNa-Liu. (2026). *Juris Memo* [Computer software]. https://github.com/EileenNa-Liu/juris-memo

GitHub provides APA and BibTeX citations through **Cite this repository**. Copies and substantial portions of the code must retain the copyright and permission notices under the [MIT License](LICENSE).
