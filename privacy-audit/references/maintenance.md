# Refresh the offline bundle

Audits need no network or Python packages. For a requested refresh, use Python 3.10+ with `pypdf==6.21.4` in an isolated environment. From the skill directory run `python scripts/update_laws.py`. Keep local annotations outside the generated `references/laws/` directory.

Review [sources and dates](laws/SOURCES.md) and the resulting diff before distribution. Check the EU editions against EUR-Lex, including later corrections. The script fetches pinned EU editions and discovers California links marked current. If editions or layouts change, verify identifiers, page boundaries, section counts and effective dates before adapting the parser. Check California's separate monetary adjustments when thresholds matter.

On failure inspect the error and keep the prior edition. If an interruption left only `references/laws.previous`, restore that directory to `references/laws` before retrying.
