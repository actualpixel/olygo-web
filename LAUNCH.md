# Olygo website — pre-launch mode

The site currently runs in **coming-soon mode**:

| File | What it is |
| --- | --- |
| `index.html` | Coming-soon page (countdown + waitlist). This is what visitors see. |
| `preview.html` | The full landing page, parked for launch day. `noindex`, so search engines skip it. |
| `privacy.html`, `terms.html`, `community-guidelines.html`, `safety.html`, `grievance.html`, `child-safety.html`, `delete-account.html`, `404.html` | Live as usual. Their nav links to sections point at `preview.html#…` for now. |

## Before going live with the coming-soon page

1. **Launch date** — in `index.html`, edit `data-launch="2026-12-19T10:00:00+05:30"` on the countdown (and the "Launching 19 December 2026" text and meta description if the date moves).
2. **Waitlist** — sign up for a form service that accepts JSON POST (e.g. Formspree, Basin, Getform), then in `index.html`:
   - set `data-endpoint="https://formspree.io/f/XXXX"` on `<form id="waitlist">`
   - add the service origin to `connect-src` in the Content-Security-Policy meta tag, e.g. `connect-src 'self' https://formspree.io;`

   Until an endpoint is set, joining opens the visitor's email app addressed to `support@olygo.in` (`data-fallback`).

## On launch day

```bash
cd web
mv index.html coming-soon.html        # keep it, or delete it
mv preview.html index.html
sed -i '' 's/noindex, nofollow/index, follow, max-image-preview:large/' index.html
sed -i '' 's#https://olygo.in/preview.html#https://olygo.in/#g' index.html
sed -i '' 's#href="preview.html\##href="./\##g; s#href="./\#waitlist"#href="./\#download"#g' privacy.html terms.html community-guidelines.html safety.html grievance.html child-safety.html delete-account.html 404.html
```

Then replace the placeholder App Store / Google Play links in `index.html` (search for `TODO`).

## Legal pages (drafts — need counsel approval)

Privacy, Terms, Community guidelines, Safety Tips, Grievance, Child Safety and Delete Account are drafts. Resolve every `<mark class="todo">…</mark>` and obtain approval before removing draft notices or assigning approved effective dates. See [India compliance readiness](COMPLIANCE_READINESS.md) for the owner inputs, version archive workflow, and publication sequence. Do not deploy drafts as approved policies. Find what is left with:

```bash
grep -n 'class="todo"\|draft-note' *.html
```

## Showing legal pages in the mobile app

Open the policy URL with `?embed=true` in a WebView or in-app browser (SFSafariViewController / Custom Tabs) to hide the site header and footer. Add `&theme=dark` or `&theme=light` to match the app. Otherwise the page uses the browser’s saved Olygo theme or the system preference.

| Screen in app | URL |
| --- | --- |
| Privacy policy | `https://olygo.in/privacy.html?embed=true` |
| Terms of service | `https://olygo.in/terms.html?embed=true` |
| Community guidelines | `https://olygo.in/community-guidelines.html?embed=true` |
| Safety tips | `https://olygo.in/safety.html?embed=true` |
| Grievance redressal | `https://olygo.in/grievance.html?embed=true` |
| Child safety standards | `https://olygo.in/child-safety.html?embed=true` |
| Delete account | `https://olygo.in/delete-account.html?embed=true` |

Use `https://olygo.in/delete-account.html` for the Play Console.

WebView settings: allow the site's JavaScript, restrict canonical document paths and explicitly approved resource origins, and verify safe handling of external links. The archive URLs also support `embed=true` and `theme`. Android resource origins for existing fonts are `https://fonts.googleapis.com` and `https://fonts.gstatic.com`.
