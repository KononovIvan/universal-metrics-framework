# Publishing UBMF

The English operational guide in en/ is the source of truth. The site is built automatically from an explicit public allowlist in tools/build_pages.py. Russian files, research, maintainer files, checkpoints and discussion documents are not published. New operational modules need to be added to the allowlist and MkDocs navigation. Public page projection removes maintainer-only links; originals remain unchanged. The public GitHub repository itself remains accessible separately.

## Enable GitHub Pages once

1. In repository Settings → Pages → Build and deployment, select GitHub Actions as Source.
2. Open Actions → Publish UBMF documentation → Run workflow (main), or rerun the failed deployment after enabling Pages.
3. Confirm a successful deployment. Site: https://kononovivan.github.io/universal-metrics-framework/
4. Methodology reference: https://kononovivan.github.io/universal-metrics-framework/llms.txt
   Execution entry (with the current customer brief/data attached): https://kononovivan.github.io/universal-metrics-framework/execute.txt
   The execution entry prepends an explicit task command to the same generated `llms.txt`; methodology and links are not maintained twice.
   Direct starting document: https://kononovivan.github.io/universal-metrics-framework/markdown/START_HERE.txt

Thereafter pushes changing en/ or build configuration trigger deployment. The pipeline validates local links strictly, verifies expected rendered pages and exports Markdown syntax as plain-text files with absolute interdocument links. No local installation is needed.

## Optional local preview

From the repository root:

    python -m pip install -r requirements-pages.txt -r execution/requirements.txt
    python tools/build_pages.py prepare
    python -m mkdocs build --strict
    python tools/build_pages.py export

Serve the generated site under the repository base path if testing absolute links. The site URL is configured for the GitHub Pages project address. The site is not an access-control boundary; excluded source documents remain available in the public repository.
