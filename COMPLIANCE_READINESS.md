# India compliance website readiness — 20 December 2026

The seven current pages remain drafts until the approved content and effective dates are supplied. The archive starts empty. Do not expose these drafts as approved policies or publish compliance configuration from them. The backend's `main` contract is authoritative; this work changes the website only.

## Canonical pages and version archive

| Document | Current page | Immutable URL pattern |
|---|---|---|
| Terms | `/terms.html` | `/policies/terms/{version}.html` |
| Privacy | `/privacy.html` | `/policies/privacy/{version}.html` |
| Community | `/community-guidelines.html` | `/policies/community-guidelines/{version}.html` |
| Child Safety | `/child-safety.html` | `/policies/child-safety/{version}.html` |
| Safety Tips (optional config document) | `/safety.html` | `/policies/safety/{version}.html` |
| Grievance | `/grievance.html` | `/policies/grievance/{version}.html` |
| Account Deletion | `/delete-account.html` | `/policies/delete-account/{version}.html` |

All URLs use `https://olygo.in`. `/policies/` lists archived editions using `policies/versions.json`. The current pages remain independently accessible. For the initial complete archive set, the prepared manifest also points to versioned grievance and deletion URLs, ensuring embedded cross-links are permitted. Keep the current `/grievance.html` and `/delete-account.html` accessible to normal browsers and use the current deletion page for external store listing links. The Android policy reader permits configured document paths and exact queries, so link targets in a new archive set and the active configuration must be coordinated. Older archive links remain available in normal browser navigation even when Android's active configuration changes.

### Creating approved versions (future owner-approved operation)

1. Finalize all substantive wording and contact details in the current HTML files, resolve review markers, obtain approval, and display `Effective date: YYYY-MM-DD` with the actual approved value in each source. Do not remove approval markers as a substitute for approval. The version identifier must be approved and 1–80 characters, beginning with an ASCII letter or digit and containing only letters, digits, `.`, `_`, or `-`.
2. Prepare an operator-owned JSON plan with two keys: `versions` maps document stems to objects with `version` and `effectiveDate`; `publish` is an array of document stems to archive in this run. For the first complete set, include all participating documents in both. For a later revision, include unchanged archived versions in `versions` as link targets but list only newly approved versions in `publish`. Example shape (the nulls deliberately require owner input):

```json
{
  "versions": {
    "terms": {"version": null, "effectiveDate": null},
    "privacy": {"version": null, "effectiveDate": null}
  },
  "publish": ["terms", "privacy"]
}
```

3. From the website repository run `python3 scripts/archive-policies.py --check`, then, only after approval, `python3 scripts/archive-policies.py --plan /absolute/path/to/approved-plan.json`. The tool rejects drafts, missing effective dates, existing version filenames, and unrecorded historical targets. It converts asset and cross-policy href/src paths to stable root URLs, uses the version-specific canonical URL, and records the SHA-256 of the local snapshot for integrity checking. The approved body text is preserved. It does not deploy or publish backend configuration.
4. Check `python3 scripts/archive-policies.py --check` again. Review the new snapshots and ledger together. Never edit or delete an archived HTML file, even when changing contacts or wording. Publish a new version instead. If interruption leaves an archive lock or unrecorded files, inspect the incomplete operation and reconcile only newly created unpublished files before retrying. Never remove existing published history. Commit the immutable views and ledger together only after approved review. Integrate `--check` into release verification and additionally compare archived files/ledger against the prior approved deployment to prevent coordinated edits to both.
5. For approved historical HTML URLs use `?embed=true&theme=light` or `?embed=true&theme=dark` only in the client. The manifest uses the canonical URL without embed/theme. The archive bytes are identical for ordinary and embedded requests; query parameters control presentation via JS and CSS. Versioned stylesheet/JS behavior and cross-links must remain compatible over time. No legal text is injected at runtime.
6. Serve the website on the existing hosting service after owner approval. The local feature branch is ahead of the observed deployed `main` baseline; confirm the reviewed changes reach the configured publishing branch (or deployment source) using the owner's normal GitHub Pages workflow. Do not deploy until the approved current and archived pages are ready. Verify the domain/CNAME, public direct 200 HTML responses without redirects, normal and embedded modes, the archive listing, and all internal links. Fetch the final hosted response bytes with the publisher's HTML Accept header and compare SHA-256 with the local archive integrity ledger. Only then fill the manifest's final `contentSha256` values. Do not use local fixture hashes for production acceptance.

## Consolidated owner checklist

| Item | Supplied value or remaining input | Files and sections |
|---|---|---|
| Legal entity | Olygo (supplied); confirm formal legal identity for legal approval | `terms.html#agreement`, `privacy.html#who-we-are` |
| Registered address | KSD Enclave, Kondapur, Hyderabad - 500038 (supplied) | Terms agreement, privacy who we are |
| General support | support@olygo.in (supplied) | All page footers, `terms.html#account`, `terms.html#contact`, `grievance.html#other`, landing waitlist fallback and structured metadata |
| Grievance Officer | Ranbijay Singh Deo; support@olygo.in; KSD Enclave, Kondapur, Hyderabad - 500038; +91 9890987689 (supplied); confirm designation and hours | `grievance.html#officer`, `#how`, `#timelines`, `#appeal` |
| Child safety | Vijay Kumar, safety@olygo.app (supplied); confirm designation and staffing | `child-safety.html#contact`, `#prevention`, `#response`; `community-guidelines.html#adults-only`; `safety.html` |
| Privacy and deletion contact | support@olygo.app (supplied); confirm responsible person's name/designation | `privacy.html#rights`, `#contact`; `grievance.html#other`; `delete-account.html#web` |
| Age | 18 (supplied and backend-enforced) | Terms eligibility, Privacy age, Community adults-only, Child Safety prevention |
| Policy versions/effective dates | Missing approved IDs and dates for all seven pages; existing displayed last-updated dates are draft history, not approved effective dates | Page headers, archive plan, compliant document versions/URLs in India manifest |
| Configuration version | Owner must choose unique initial version | India compliance manifest |
| Governing-law venue | Confirm court city and jurisdiction language | `terms.html#law` |
| Data processor locations and lawful processing | Confirm processing jurisdictions, provider inventory, consent/withdrawal controls, optional photo verification, breach response and privacy-rights processes | `privacy.html#service-providers`, `#consent`, `#verified-photo`, `#rights`, `#security` |
| Retention, legal hold, deletion and backups | Approve actual retention and infrastructure behavior; no unverified fixed periods promised | `privacy.html#retention`, `#delete`, `#age`; `delete-account.html#deleted`, `#kept` |
| Underage report label | Approve the exact user-facing label for `underage`; five existing Android fallback labels remain candidates | India manifest; `child-safety.html#report` |
| Location purpose | Existing `privacy.html#location` text is a candidate; approve purpose, optional precise location and manual selection disclosure | Privacy location, India manifest |
| Grievance response | Confirm intake/reference IDs, staffing, response, escalation and appeal deadlines with counsel/operations | `grievance.html#timelines`, `#appeal`; Terms moderation |
| Child safety operations | Confirm trained reviewer, restricted evidence access, escalation, moderation decisions, external reporting process | `child-safety.html#prevention`, `#response`; Community reporting |
| Web deletion and identity proof | Establish verified ownership channel, including deactivated/social-only accounts, request tracking and completion | `delete-account.html#web`, `#kept`; Privacy deletion |
| Other policy commitments | Review paid features, licences, disclaimers, moderation, user rights and safety guidance against actual capabilities and independent legal guidance | Terms paid/moderation/legal sections; Privacy rights/security; Community and Safety drafts |

Prior drafts mentioned candidate periods of 30 days for deletion/backups, 180 days for registration details, one year for logs, three years for safety records, two years of inactivity with 48 hours' notice, 90 days for privacy rights, and grievance responses at 24 hours, 2 hours, 36 hours and 7 days. These are unapproved candidates requiring independent legal and operational review, not commitments in this technical package. Prior photo-verification candidates were immediate selfie deletion after the check and up to 30 days for a failed-check review. The former draft also mentioned a 30-day appeal window and three-month rule reminders. All require confirmation. Resolve remaining `todo`/`draft-note` elements only after approval.

## Backend capabilities and dependencies

`chum-api` currently exposes authorized `DELETE /api/profile/delete` and `POST /api/profile/deactivate`, plus password-based `POST /api/profile/reactivate`. Deactivation invalidates sessions/device state and makes the profile inactive. Permanent deletion removes the user in a database transaction and enqueues asynchronous media cleanup; provider cleanup, retained reports and backups require operational verification. No confirmed public web deletion workflow, ownership-proof endpoint, queue or guaranteed email completion deadline exists. The website supplies a contact channel but does not simulate that workflow. Underage reporting records a safety escalation marker; a restricted reviewer queue, audit access and real response process require operational setup. No automatic external reporting or moderator workflow is promised. The backend configuration requires approved hosts, active configuration and approved hashes; its publication command remains separate from this website archive tool.

## Dependencies and browser checks

The existing Pacifico and Plus Jakarta Sans are still served from Google Fonts to preserve the current appearance without introducing unverified font binaries or license packaging. If retained, allow only `https://fonts.googleapis.com` and `https://fonts.gstatic.com` as additional Android policy resource origins, or later self-host approved licensed font files with their license notices. First-party CSS, JS, logo, and icons resolve from `https://olygo.in`. No Android configuration changes were made. In Android the existing restricted reader also needs safe external mail/phone/authority-link handling validation.

There is no website bundler or package build. Run `python3 scripts/test_archive_policies.py` and `python3 scripts/archive-policies.py --check`. Serve locally with `python3 -m http.server 8000 --bind 127.0.0.1` from `web/`. For each current and approved archive page check HTTP 200, root assets, canonical URL, normal desktop and 390 × 844 mobile appearance, mobile menu, both embed themes, hidden header/footer, linked policies, unchanged main text, and version index. Compare response SHA-256 without and with `?embed=true&theme=dark` on approved hosted pages. In Android after configuration approval, verify direct canonical retrieval, both themes, cross-document links, support/grievance/deletion destinations, underage reason and location disclosure. Test authenticated acceptance only after public configuration is available. Do not publish any draft or fixture version.
