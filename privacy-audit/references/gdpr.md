# EU GDPR technical review

Search for `## Article N` in the [consolidated GDPR](laws/eu-gdpr.md). Read through the next heading. Use the [original publication](laws/eu-gdpr-original.md) for numbered recitals and preamble. Prefer corrected article wording.

- **Scope and roles.** Check Articles 2–4 and 26–28. Distinguish EU establishment, offering to people in the Union and monitoring there. Locale support alone is weak evidence. Identify who determines purposes and means. Treat linkable pseudonyms as potentially personal.
- **Purpose and collection.** Compare form fields, permissions, schemas and downstream reuse against purpose, minimization, accuracy and retention (5, 6, 25). Consent is one possible basis. If relied on, trace affirmative choice, scope, withdrawal and queued events (7–8). Check special categories and criminal data separately (9–10). Do not infer an unlawful basis from missing consent code.
- **Rights.** Trace notice triggers, identity checks, access, corrections, erasure, restriction, notification to recipients, portability, objections and automated decisions (12–22). Follow identifiers into derived tables and processors. Test exemptions, retention holds, restored backups and re-import paths. A missing endpoint alone cannot establish that a right is unavailable.
- **Protection.** Check tenant boundaries, least privilege, exports, logs, transport, recovery and deletion schedules against risk (5, 25, 32). Flag technical evidence relevant to breach handling or high-risk assessment (33–36) without guessing incident dates or internal procedures.
- **Transfers.** Trace destinations and onward routing (44–49). A foreign vendor name alone proves neither a transfer nor absence of safeguards. Identify the recipient, access path and facts still needed.
