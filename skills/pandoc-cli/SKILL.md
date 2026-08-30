---
name: pandoc-cli
description: Use when documents must be converted between text-centric formats through Pandoc. Do not use for layout-critical PDF or Office editing, tracked changes, or interactive document authoring.
---

# Pandoc

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

Document converter for formats including Markdown, HTML, PDF, DOCX, LaTeX, and EPUB.

- **Official site:** https://pandoc.org
- **Docs:** https://pandoc.org/MANUAL.html

## Common Commands

### Markdown Conversions
```bash
pandoc input.md -o output.html                        # Markdown to HTML
pandoc input.md -o output.pdf                         # Markdown to PDF (requires LaTeX)
pandoc input.md -o output.docx                        # Markdown to Word
pandoc input.md -o output.epub                        # Markdown to EPUB
pandoc input.md -s -o output.html                     # Standalone HTML (full page)
```

### HTML Conversions
```bash
pandoc input.html -o output.md                        # HTML to Markdown
pandoc input.html -o output.pdf                       # HTML to PDF
pandoc input.html -t gfm -o output.md                 # HTML to GitHub Flavored Markdown
```

### Word/Office
```bash
pandoc input.docx -o output.md                        # DOCX to Markdown
pandoc input.docx -o output.html                      # DOCX to HTML
pandoc input.md --reference-doc=template.docx -o output.docx  # Use Word template
```

### LaTeX
```bash
pandoc input.tex -o output.html                       # LaTeX to HTML
pandoc input.md -o output.tex                         # Markdown to LaTeX
pandoc input.md --pdf-engine=xelatex -o output.pdf    # PDF with XeLaTeX
```

### Options
```bash
pandoc input.md -s --toc -o output.html               # Table of contents
pandoc input.md -s --css=style.css -o output.html     # Custom CSS
pandoc input.md --template=my-template -o output.html # Custom template
pandoc input.md -V geometry:margin=1in -o output.pdf  # PDF margins
pandoc input.md --highlight-style=tango -o output.html # Code highlighting
pandoc input.md --metadata title="My Doc" -o output.html
```

### Multiple Inputs
```bash
pandoc ch1.md ch2.md ch3.md -o book.pdf               # Concatenate files
pandoc ch1.md ch2.md ch3.md --toc -o book.epub         # Book with TOC
```

### Format Detection
```bash
pandoc --list-input-formats                            # List input formats
pandoc --list-output-formats                           # List output formats
```

## Agent Best Practices

- Pandoc infers format from file extension - use `-f` and `-t` to be explicit
- Use `-s` (standalone) for complete documents, not fragments
- PDF output requires LaTeX (install with `brew install --cask mactex-no-gui`)
- Use `--toc` for automatic table of contents generation
- Use `--template` for consistent formatting across documents
- Pipe stdin/stdout: `echo "# Hello" | pandoc -f markdown -t html`
- Use `--wrap=none` to prevent line wrapping in output

## Example Workflows

### Convert project docs to HTML site
```bash
for f in docs/*.md; do
  pandoc "$f" -s --css=style.css -o "${f%.md}.html"
done
```

### Generate PDF report from Markdown
```bash
pandoc report.md -s --toc -V geometry:margin=1in -o report.pdf
```
