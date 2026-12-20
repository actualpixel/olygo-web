# Olygo — final policy approval checklist

Review date: 20 December 2026. Status: **approval pending; do not archive, deploy or publish the compliance revision yet.**

Scope: source-level comparison of all seven current website drafts, [website readiness](COMPLIANCE_READINESS.md), [backend publication validator](../chum-api/src/validators/compliance.validators.ts), [publisher](../chum-api/scripts/compliance-config.ts), [iOS handoff](../chum-api/docs/IOS_IMPLEMENTATION_HANDOFF.md), and prepared manifest `/tmp/olygo-india-compliance-prepared.json`. Website `main` is at `daabd2e`, backend `main` at `a70387c`, Android `main` at `77bb7bd`, and committed iOS `master` at `37e4d15`. Existing iOS uncommitted changes are outside the committed reference. This is engineering and content review. Counsel must independently approve legal obligations, wording and effective dates; operations must confirm service capabilities. No live account, database, deployment or policy publication tests were performed in this review.

## 1. High-priority finding: private data in other-member API responses

**Technical launch blocker.** Privacy §6 Location and §7 Who can see your data promise that other members never see precise location, email or exact DOB. The backend source contradicts this guarantee:

- [`ProfileRepository.findByFilters` and `findManyByIds`](../chum-api/src/repositories/profile.repository.ts) both serialize the complete `toApiProfile` representation, including `registration.email`, `registration.dateOfBirth`, `basicDetails.location.lat`, `.long`, `locationGeo.coordinates`, settings and potentially `privacyAndSafety.blockContacts`. The exact DOB and email are populated from the registration fields when present. Phone number is not part of this serializer; do not infer it is also exposed.
- [`MatchService.getRecommendations`, liked/liked-me and matches](../chum-api/src/services/match.service.ts) return those representations to other authenticated eligible members. [`MatchController`](../chum-api/src/controllers/match.controller.ts) passes `result.data` to JSON without another field filter. A client hiding fields in its UI does not prevent their receipt via API.
- This is a confirmed source-level exposure path if the affected fields are populated and endpoints are reached. No real-user response or deployed data was inspected. It affects both mobile clients and the privacy assurance regardless of current mandatory configuration availability.

Required future engineering correction: use a narrow public-profile DTO for every cross-account response (including recommendations, likes, matches and any receipt/reconciliation path that embeds profiles); keep raw/self-profile data behind owner authorization. Compute public age from DOB and return coarse location/distance rather than raw coordinates; remove registration email/DOB, private contact lists, account identifiers and settings unless genuinely necessary and approved. Review Android/iOS consumers, including current age calculations from registration DOB, and supply explicit supported public fields. Add integration tests asserting private fields are absent for another member while self-profile data remains available. Verify response, logs, cache and mobile behavior against isolated accounts. Obtain owner approval and legal review of the resulting disclosure before publication. Do not substitute broader disclosure for remediation without an explicit product/legal decision.

## 2. Consolidated decisions and remaining placeholders

The table covers all 21 remaining `todo` markers (Terms 2, Privacy 7, Community 1, Child Safety 4, Safety 0, Grievance 5, Deletion 2), seven draft banners, incomplete manifest inputs, and additional source-review findings. IDs identify the exact affected HTML sections. Categories indicate the primary dependency, with additional owners noted as needed. A prerequisite marked **Block** must be resolved before final approval/publication of the affected policy; optional improvements can be deferred. Existing supplied contacts are recorded separately in §4.

| Category | Decision / missing item | Recommendation and publication gate | Affected policy section / configuration |
|---|---|---|---|
| Owner approval | Formal legal entity name and registered address | Confirm whether supplied Olygo is the registered legal entity name and whether supplied KSD Enclave address is the registered address. Counsel confirm legal identity. **Block** | `terms.html#agreement`, `privacy.html#who-we-are` |
| Owner approval | Grievance designation and operating hours (2 markers) | Confirm professional designation for Ranbijay Singh Deo and coverage hours; prior draft candidate Monday–Friday 10:00–18:00 IST is unapproved. **Block** | `grievance.html#officer` |
| Owner approval | Child-safety designation (1 marker) | Confirm Vijay Kumar's designation and availability as designated contact. **Block** | `child-safety.html#contact` |
| Owner approval | Privacy responsible person (1 marker) | Provide name and designation; approved contact mailbox supplied. **Block** | `privacy.html#contact` |
| Owner approval | Approved version IDs, effective dates and seven draft banners | Approve initial `1.0.0` for all seven, supply actual effective date per document, approve final wording, remove draft banners only after approval. Last-updated dates are draft history. **Block** | All seven page headings and archive plan |
| Owner approval | Configuration revision | Proposed `IN-1.0.0` passes format validation; confirm unused at release. **Block** | Manifest `configVersion` |
| Owner approval | Underage and remaining report labels | Approve `Suspected underage user` for `underage`; confirm existing five labels in §5. **Block** | Manifest `reporting.reasons`; `child-safety.html#report`, `community-guidelines.html#reporting` |
| Owner approval | Location-purpose disclosure | Approve proposed text in §6 only with engineering remediation of private profile exposure. **Block** | `privacy.html#location`, `#who-sees-it`; manifest `location.purposeDisclosure` |
| Owner approval | Product scope: verification, premium, marketing, analytics, contact blocking | Confirm launch features and whether to remove unsupported references or reserve explicitly future wording. **Block** | `privacy.html#data-we-collect`, `#why-we-use-it`, `#consent`, `#verified-photo`; `terms.html#verification`, `#paid`; `delete-account.html#subscriptions` |
| Owner approval | Website waitlist and non-member contacts | Confirm whether coming-soon waitlist remains; disclose email-form fallback/direct mail, any future form processor, purpose and retention. Site currently opens email app when endpoint unset. **Block if retained** | `privacy.html#data-we-collect`, `#service-providers`; `index.html` waitlist and `assets/js/coming-soon.js` |
| Legal review | Substantive Terms and Privacy | Review contract eligibility, one-account rule as a conduct rule, content licence/IP and surviving copies, disclaimers, liability cap, indemnity, consumer rights and legal venue. Do not assume registration prevents duplicate accounts, or that legal drafting establishes compliance. **Block** | `terms.html#agreement`, `#eligibility`, `#rules`, `#content`, `#ending`, `#ip`, `#disclaimers`, `#liability`, `#indemnity`, `#law`; `privacy.html#who-we-are` |
| Legal review | Court city (1 marker) | Counsel must supply applicable jurisdiction; Hyderabad address does not establish agreed venue. **Block** | `terms.html#law` |
| Legal review | Separate processing purposes/withdrawal (1 marker) | Establish lawful processing and specific consent/withdrawal for necessary and optional features; policy acknowledgment is not blanket consent. Identify real controls and routes. **Block** | `privacy.html#why-we-use-it`, `#consent`, `#location` |
| Legal review | Processing jurisdictions (1 marker) and controller/provider relationships | Obtain real provider regions, data categories, contracts, cross-border safeguards and vendor roles. Revise statement that all providers process solely on instructions, where roles differ. Confirm no sale/third-party advertising and analytics commitments. **Block** | `privacy.html#why-we-use-it`, `#who-sees-it`, `#service-providers`, `#data-we-collect` |
| Legal review | Retention and deletion schedules (2 markers) | Approve per-category deletion, retention, legal hold, backups, inactivity, shared chat/evidence, logs and provider behavior with engineering/operations. Prior numerical periods in readiness guide remain candidates only. **Block** | `privacy.html#retention`, `#delete`; `delete-account.html#deleted`, `#kept`; `terms.html#content` |
| Legal review | Grievance obligation and appeal route (2 markers) | Counsel confirm applicable obligations, deadlines, escalation and appeal route for actual India service; confirm GAC/Data Protection Board references. **Block** | `grievance.html` intro, `#appeal`, `#timelines`; `privacy.html#rights`, `#contact` |
| Legal review | Community/Safety/Child Safety substantive rules and external helplines | Approve conduct prohibitions, age policy, emergency and reporting guidance, authority names/URLs/telephone availability and locale applicability; verify independently against official sources before release. **Block** | `community-guidelines.html#be-real`, `#adults-only`, `#sexual-content`, `#legal`, `#offline`; `child-safety.html#prohibited`, `#response`, `#report`; `safety.html#online`, `#meeting`, `#emergency`; Terms safety/rules |
| Legal review | Disclosures about third-party billing, refunds and subscriptions | If purchases deferred, remove current purchase claims; if later offered, establish real store processes, cancellation/refund terms and consumer-rights wording. **Block if included** | `terms.html#paid`, `delete-account.html#subscriptions` |
| Operational implementation | Rule reminder process (1 marker) | Confirm required frequency with counsel and implement scheduled delivery, content version/coverage and evidence. No established quarterly reminder job found. **Block** | `terms.html#enforcement` |
| Operational implementation | Verified Photo/biometrics (1 marker) | No verified end-to-end selfie validation and reviewer/retention flow audited. Confirm real collection/check, deletion, access, consent/withdrawal and any biometric processing, or remove launch claim. **Block if retained** | `privacy.html#data-we-collect`, `#verified-photo`; `terms.html#verification` |
| Operational implementation | Privacy rights identity verification/deadlines (1 marker) | Define verified requester access/correction/erasure/nomination/grievance workflow and tickets, deadlines, safeguards and completion evidence. Existing contact email is an intake channel only. **Block** | `privacy.html#rights`, `#contact`, `#delete` |
| Operational implementation | Minor-account handling/retention (1 marker) | Define suspected/confirmed underage cases, review, safe age-correction evidence, support and deletion/legal holds. Do not promise automatic minor deletion or identity verification. **Block** | `privacy.html#age`, `child-safety.html#prevention`, `#response` |
| Operational implementation | Community report review and enforcement (1 marker) | Establish reviewer staffing, permissions, case triage, evidence/reporter confidentiality, decisions, audit and appeal. Report submission alone is implemented. **Block** | `community-guidelines.html#reporting`, `terms.html#enforcement`, `safety.html#reporting` |
| Operational implementation | Child-safety review and escalation (1 marker) | Designate trained reviewers, authorized escalation and coverage; test priority routing. **Block** | `child-safety.html#prevention` |
| Operational implementation | Child-safety removal/enforcement and evidence/reporting (2 markers) | Establish restricted evidence storage/access, escalation, authorized moderation/removal/ban, legal notification, reporting to appropriate authority and audited handling. Underage marker exists; no assurance of an staffed queue or automatic reporting. **Block** | `child-safety.html#response`, `#report` |
| Operational implementation | Grievance intake/acknowledgment/escalation/deadlines (1 marker) | Confirm mailbox and phone monitored, responsible reviewer, ticket ID, response/appeal process and evidence. Do not reinstate unverified timelines. **Block** | `grievance.html#how`, `#timelines`, `#appeal` |
| Operational implementation | Deletion without app (1 marker) | Establish identity verification, request intake/status, authorized completion and audit for inaccessible, inactive and social-only accounts. Never request password or OTP by email. **Block** | `delete-account.html#web`; `privacy.html#delete`, `#rights` |
| Operational implementation | Security, incidents, disclosure/retention claims without markers | Confirm actual keys/access/logging/monitoring, incident response, breach notifications, staff access, backups/CDN and deletion worker health. No claim of all incident response steps operational on source alone. **Block** | `privacy.html#who-sees-it`, `#retention`, `#security`; `delete-account.html#deleted`, `#kept` |
| Technical implementation | **Private data exposure** (confirmed source path) | Correct public DTO and verify both mobile client contracts per §1. Includes raw coordinates, email, exact DOB and potentially private settings/contact list. **Block** | `privacy.html#location`, `#who-sees-it`; manifest location disclosure; backend discovery/likes/matches |
| Technical implementation | iOS compliance parity and secure authentication | Implement and validate mandatory READY routing, explicit version acceptance, website policies, secure credential storage, nonce Google linking, DOB remediation, runtime gates and protective actions before iOS launch. Handoff documents existing gaps; current Android behavior cannot establish iOS parity. **Block iOS launch** | `terms.html#agreement`, `#changes`, `#ending`; `privacy.html#consent`, `#changes`, `#delete`; iOS handoff |
| Technical implementation | SMS and verified-photo/premium availability | SMS adapter is unconfigured; do not advertise phone OTP as available launch authentication. Verified photo flag is not evidence of selfie identity checks (see §3). Android release premium preview unavailable; no end-to-end billing/entitlement validation. Remove or clearly condition clauses unless features are implemented/approved. **Block misleading statements** | `privacy.html#data-we-collect`, `#verified-photo`; `terms.html#verification`, `#paid`; deletion subscriptions |
| Technical implementation | Web deletion and account recovery | Build or agree a verified, authorized path for users without usable session, including deactivated and social-only users, with safe proof, status and retry behavior; Apple token revocation and provider obligations also pending iOS launch review. **Block launch** | `delete-account.html#web`; `privacy.html#delete`, `#rights`; iOS handoff |
| Technical implementation | Report reason coverage and routing | Confirm underage reason is rendered for profile and chat, conversation/message evidence authorization, confidential report responses, report/block behavior and restricted access. Do not promise separate child-safety reason if only `underage` code exists. **Block** | `child-safety.html#report`, `community-guidelines.html#reporting`, `safety.html#reporting`; manifest |
| Technical implementation | Policy version/archive/hash values and approved hosts | After content sign-off, publish seven immutable pages with approved dates, resolve `{version}` URLs, record final SHA-256 of hosted policy bytes, configure `COMPLIANCE_APPROVED_HOSTS=olygo.in`, confirm fresh active revision. **Block** | All archive paths; manifest document `version`, `url`, `contentSha256`, contacts grievance and deletion URLs |
| Technical implementation | Render deployment, production Android/iOS and website verification | Previous live checks recorded 503 and zero active India revisions; website `main` has advanced since that audit, so verify deployment after approval, migrations/active config and provider/worker states. Android WP9E production environment/signing/OAuth/Firebase mismatch/Maps/recovery/App Links/lint and WP9F device tests remain pending. **Block launch** | Compliance API, mobile handoff and production setup |
| Technical implementation | UI/navigation and external links | Verify actual Settings path on both variants/platforms, conditional Account actions while restricted, website canonical links/theme, browser external links, mail/tel/contact handling; correct Terms §10 malformed comma/Capital `If`. **Block incorrect instructions** | `terms.html#ending`, `privacy.html#delete`, `delete-account.html#in-app`, `#web`, `grievance.html#officer`; Child Safety links |
| Optional improvements | Local hosted fonts and source cleanup | Existing Google Fonts can be retained with approved resource origins; self-host licensed fonts later. Add consistent body version annotation, accessibility checks and public archive discoverability checks without changing immutable legal text. | Website CSS/JS/embed; Android debug/release policy origins; archive index |

## 3. Source-level claim review by subject and document

| Policy claim / domain | Source evidence and finding | Recommended resolution |
|---|---|---|
| Personal information in Privacy §2 | [`schema.prisma`](../chum-api/prisma/schema.prisma) stores names, email, phone, password hash or social identity, DOB, verification state, age restriction, user/device IDs, refresh-token hashes, profile data and settings, photos, lifestyle, preferences, actions/receipts, messages/attachments, notification tokens and delivery metadata, report and evidence references, policy acceptance version/date/platform/app version. The draft omits authentication/session/identity identifiers, policy evidence, chat attachments, optional public/profile attributes and several technical records. | Expand categories accurately; distinguish data you supply, generated data, provider data and optional fields; disclose versioned acceptance evidence and identifiers. Do not claim all categories for every user. Confirm actual email/SMS/log/waitlist contents and backend retention. |
| Privacy §6–7 location and recipient assurances | Android `DiscoveryFilters.kt` serializes near-me `lat`/`long` query coordinates, city and everywhere modes; `profile.repository.ts` stores lat/long and `match.service.ts` uses PostGIS distance filtering; Android FusedDeviceLocation/Geocoder and committed iOS `LocationSearchViewController`/`ModernFiltersViewController` use location permission and geocoding. Manual selection is supported. Raw coordinates/email/DOB are exposed by the public profile serializer (§1). Exact location may be collected/stored/returned, even if UI displays city/distance. | Fix public DTO, including client-compatible age/coarse-distance fields. Keep optional device access and manual city explanation, clarify revocation through device settings stops future access but does not itself erase stored information. Do not promise never sharing until fixed and verified. Confirm whether approximate distance is actually shown on both clients. |
| Email/password, OTP and social sign-in | [`auth.service.ts`](../chum-api/src/services/auth.service.ts) implements email/password, OTP/reset, token sessions, verified Google/Apple/Facebook routes; provider subjects, verified emails and names are used. Google linking uses proof/nonce. Android supports Google only and encrypted session storage. iOS committed Google/Apple flows lack the latest handoff work. [`sms-otp.provider.ts`](../chum-api/src/sms/sms-otp.provider.ts) explicitly has `configured: false`; legacy phone verification fields exist. | Specify available flows (email OTP, password, Google Android/iOS, Apple on iOS only after validated); phone number may be collected but SMS currently unconfigured. Confirm whether Facebook is enabled/accessible before disclosure. Do not claim every user provides phone/verified mobile or receives a social data field. Include provider subject, device/session/security metadata and Apple private relay if applicable. |
| Photos and chat media, Terms §5 and §6; Privacy §§2,5,8 | [`profile.service.ts`](../chum-api/src/services/profile.service.ts) supports profile uploads and configured S3 presign paths; [`chat-media.service.ts`](../chum-api/src/chat/chat-media.service.ts) uses private Supabase bucket, signed media links with scoped access. `Photo.isVerified` is persisted from optional `photoObj.isVerified` in repository/validator and used for verified filtering; no confirmed trustworthy selfie verification workflow. No verified claim of identity/background check. | Add attachments and metadata (message text, images, signed access, reports). Confirm exact upload/storage paths, upload processing and any client EXIF stripping before promising metadata controls. Review user content licence and shared-copy deletion wording. Treat verified-photo as future or fix flag trust boundary and implement review, retention and consent before launching; no identity assurance from client-supplied flag. |
| Account deletion/deactivation, Terms §10, Privacy §§9–11, deletion page | [`profile.routes.ts`](../chum-api/src/routes/profile.routes.ts) and [`chat-account-lifecycle.service.ts`](../chum-api/src/chat/services/chat-account-lifecycle.service.ts) implement authenticated deletion, deactivate/revoke, and password reactivation. Delete transaction deletes chat data/conversations involving profile, enqueues delayed profile-media cleanup, deletes user with cascades, and revokes presence. Retained reports, asynchronous provider cleanup, backups/shared copies need actual verification. Reactivation checks password; social-only requires a separate solution. | Keep permanent/deactivation distinction, accurately describe affected shared chat behavior and async cleanup, remove absolute immediate erasure or fixed period claims. Confirm actual iOS/Android menu locations and authorized restricted actions. Web page is an email intake, not an implemented web deletion system. Provide a verified operational flow before promising completion. |
| Data storage, retention and subprocessors, Privacy §§8–9 | PostgreSQL/Supabase and Render are identified in prior audit; storage source supports Supabase profile/chat buckets and optional AWS S3; Resend and SMTP fallback in mailer, Firebase/FCM and APNs for push, Google/Apple identity, optional Facebook verified path, Google Maps/Android geocoder and Apple MapKit/CoreLocation/geocoder where used; Google Fonts website resources. Committed iOS Podfile/lock includes Firebase/Core → FirebaseAnalytics; `AppDelegate` calls `FirebaseApp.configure()`. No runtime analytics collection/consent or region audit performed. Website waitlist fallback opens email client if no form endpoint. | Include actual configured providers and SDK data flows, including identity, maps, fonts and any analytics/telemetry; verify production configuration, privacy settings, regions, contracts, storage/CDN/backup policies, consent, purpose and retention. Do not assume Firebase analytics disabled or enabled from dependency alone. Confirm any SMTP/Mail, S3, Facebook, future SMS or waitlist provider before claiming live processing. |
| Underage policy and consent, Terms §§1–2, Child Safety, Privacy §§4,13–14 | [`policy-acceptance.service.ts`](../chum-api/src/services/policy-acceptance.service.ts) and product guards require verified email, DOB and age 18 with current required versions. Social registration can start before DOB is known; age restrictions persist; reports do not auto-delete or determine age. Mandatory Terms + Privacy only; Community/Child Safety are required documents/rules but not separately recorded acceptances. Android implements gate; iOS integration pending. | State product access is adults-only, account creation may precede DOB for social flows, data already collected before restriction requires approved handling. Avoid absolute “we do not knowingly collect” unless reviewed against actual flow. Keep explicit version-based acceptance/acknowledgment and clarify that legal consent for other purposes must be reviewed separately. |
| Moderation, reporting, confidentiality and safety | Backend generic moderation endpoint accepts profile/conversation/message context, six codes and `underage` sets `safetyEscalatedAt`. Android maps supported config labels; fallback lacks underage until config. Block/unmatch exist. Schema holds reporting evidence and IDs, no established reviewer portal/authorized moderation process or guarantee every report is reviewed. Safety §Reporting says **“our team reviews every one”**; Terms §9 claims report reviews, automatic tools and actions. Community report confidentiality/external reporting and child-safety reviewer workflows unconfirmed operationally. | Remove unconditional review promises unless staffing/workflow proven, confirm confidentiality/access rules, explain system records reports and referral channel without inventing auto-detection/ban/authority reporting. Use exact label `Suspected underage user` and distinguish separate child-safety email; test context, evidence and block/report UI across platforms. |
| Premium, subscriptions and payments | Android release `PremiumPreview.kt` displays unavailable state; debug simulation exists. Backend `Settings.premium*` fields are preferences, no audited billing/receipt/entitlement workflow. Committed iOS premium plans/UI are present but no verified StoreKit purchase lifecycle in reviewed source. | Declare paid features unavailable at initial launch if owner confirms; remove current claims of active purchases/renewals/refunds/cancellation and verified badge entitlement. Future terms conditional on actual store integration, server validation and approved legal explanation. |
| Safety, legal and user rights | Rules and safety tips are substantive editorial/legal statements, not implementations. Storage, breach notice, lawful requests, disclosure, consent rights, complaint deadlines, helplines and venue require independent legal and operations validation. | Do not infer compliance from code or previous draft. Counsel approve final wording; operations implement workflows and proof before promising timelines or response guarantees. Confirm emergency resources from official sources for the intended launch market. |

## 4. Supplied identity and contact verification

| Input | Verified website / manifest match |
|---|---|
| Olygo | Terms agreement and Privacy who we are use Olygo; formal registered entity verification remains an owner/legal item. |
| KSD Enclave, Kondapur, Hyderabad - 500038 | Terms agreement, Privacy who we are, Grievance officer address; manifest grievance postal address matches. |
| support@olygo.in | General support, policy footers, landing waitlist fallback and structured metadata, grievance mailbox; manifest support/grievance fields match. |
| Ranbijay Singh Deo | Grievance officer and manifest match. |
| +91 9890987689 | Website displays supplied formatting and `tel:+919890987689`; manifest normalizes to schema-valid `+919890987689`. |
| Vijay Kumar / safety@olygo.app | Named in Child Safety contact, safety inbox in Safety and Grievance, manifest childSafety email matches. The backend schema has no child-safety contact-person field. |
| support@olygo.app | Privacy rights/contact, web account deletion email and Grievance privacy contact. These are website operational addresses; manifest has no separate privacy or deletion email field. Preserve domain. |
| Minimum age 18 | Terms, Privacy, Community, Child Safety, schema and manifest match. |

No obsolete `hello@olygo.app`, `privacy@olygo.app` or canonical `https://olygo.app/` found in current website HTML. Website landing metadata uses `olygo.in`. Contact consistency is verified in source only; actual mailbox ownership, delivery and operational monitoring remain to be confirmed.

## 5. Proposed configuration values

| Key | Proposed value | Schema/approval result |
|---|---|---|
| `market` | `IN` | Required |
| `payload.locale` | `en-IN` | Required |
| `configVersion` | `IN-1.0.0` | Valid version syntax, confirm unique at publication |
| document/archive versions | `1.0.0` for each of the seven pages | Valid version syntax and archive path, owner approval and actual effective dates pending |
| `minimumAge` | `18` | Required exact value |
| `dateOfBirthRequired` | `true` | Required exact value |
| `requiredDocuments` | `termsOfService`, `privacyPolicy` | Required exact unique two IDs; other required docs do not get separate consent records |
| `reporting.reasons` | `spam` = `Spam`; `harassment` = `Harassment`; `inappropriate` = `Inappropriate content`; `fake` = `Fake profile`; `other` = `Other`; `underage` = `Suspected underage user` | All six supported schema codes, nonempty labels, unique codes; confirm labels with owner |
| `preciseLocationOptional` | `true` | Required exact value |
| Approved host | `olygo.in` | Valid host, set in Render after approval |

Proposed values and disclosure below passed the actual `parseCompliancePublication()` validator using an in-memory copy of the prepared manifest with synthetic 64-character hashes. This proves syntax and structural compatibility only. No hashes were generated or applied to production documents, no manifest file was modified, and no availability or publication test was run. Actual hashes and unique version check require approved published content. The existing manifest remains intentionally incomplete.

| Manifest field | Final candidate URL after version approval |
|---|---|
| `documents.termsOfService.url` | `https://olygo.in/policies/terms/1.0.0.html` |
| `documents.privacyPolicy.url` | `https://olygo.in/policies/privacy/1.0.0.html` |
| `documents.communityGuidelines.url` | `https://olygo.in/policies/community-guidelines/1.0.0.html` |
| `documents.childSafetyStandards.url` | `https://olygo.in/policies/child-safety/1.0.0.html` |
| `documents.safetyTips.url` | `https://olygo.in/policies/safety/1.0.0.html` (optional, included in proposed set) |
| `contacts.grievance.complaintUrl` | `https://olygo.in/policies/grievance/1.0.0.html` |
| `account.deletionRequestUrl` | `https://olygo.in/policies/delete-account/1.0.0.html` |

Use these exact paths without embed/theme parameters. Current public pages remain accessible. Grievance and account deletion URLs are link metadata rather than hashed policy documents in the backend schema; the website archive still preserves them as versioned pages. App-store web deletion link should use the current `/delete-account.html` page. Backend accepts URLs only for approved credential-free HTTPS hosts; direct documents must return HTML HTTP 200, no redirect, with matching published SHA-256. No date or approved content invented here.

## 6. Exact proposed location-purpose disclosure — owner approval

> You can choose your city manually. If you allow device location access, Olygo uses your location to help show nearby profiles and estimate distance. Location information may be saved with your profile or used in discovery searches. Device location access is optional, and you can change or revoke it in your device settings and continue using manual city selection.

Use the same approved wording in `privacy.html#location` and `payload.location.purposeDisclosure`. This describes observed functionality without an unverified promise about visibility or erasure. The existing prepared manifest contains the old absolute exact-location visibility promise; replace it only after approval and remediation in §1. Review `#who-sees-it` in parallel. If the service continues to retain previously submitted coordinates after permission revocation, explain the separate deletion/update process in the Privacy Policy. Do not enable live configuration until cross-account data handling is corrected and verified.

## 7. Final publication commands (future operation, not executed)

Prerequisites: owner/legal sign-off of final text, all affected technical/operational blockers resolved, assigned version and dates, verified migration/deployment state, confirmed allowed host and database connection. From the website directory, after editing all approved pages and removing only resolved markers, prepare an approved plan outside the repository. Example exact commands assume the owner approves the same actual effective date for all seven; if dates differ, provide each approved date in the plan instead. Never use draft dates or today by default.

```sh
cd /Users/akshaykumar/Documents/projects/DatingApp/web
read -r 'APPROVED_EFFECTIVE_DATE?Approved effective date (YYYY-MM-DD): '
python3 - "$APPROVED_EFFECTIVE_DATE" <<'PY'
from datetime import date
import json, sys
from pathlib import Path
approved = date.fromisoformat(sys.argv[1]).isoformat()
documents = ['terms', 'privacy', 'community-guidelines', 'child-safety', 'safety', 'grievance', 'delete-account']
plan = {'versions': {d: {'version': '1.0.0', 'effectiveDate': approved} for d in documents}, 'publish': documents}
Path('/tmp/olygo-approved-policy-plan.json').write_text(json.dumps(plan, indent=2) + '\n')
PY
python3 scripts/test_archive_policies.py
python3 scripts/archive-policies.py --check
python3 scripts/archive-policies.py --plan /tmp/olygo-approved-policy-plan.json
python3 scripts/archive-policies.py --check
```

Review newly created archive files and ledger, then obtain separate approval for source-control changes and website deployment through the existing hosting workflow. Ensure public pages and exact immutable URLs return direct HTML HTTP 200, archive index lists all seven, embed/theme navigation works, bytes match across normal and embedded requests, and no placeholders are deployed. Never publish a different body under an existing version. After deployment, copy the prepared manifest to an owner-reviewed file and enter approved versions/URLs, contact values, label and disclosure above. Populate document hashes from the deployed bytes, verifying against the local integrity ledger. The following command illustrates the non-mutating network/hash preflight and writes a **local** manifest only, after approved input values are finalized and website deployed:

```sh
cd /Users/akshaykumar/Documents/projects/DatingApp/chum-api
export COMPLIANCE_APPROVED_HOSTS=olygo.in
node -r ts-node/register - <<'JS'
const fs = require('node:fs');
const crypto = require('node:crypto');
const v = require('./src/validators/compliance.validators');
(async () => {
  const input = JSON.parse(fs.readFileSync('/tmp/olygo-owner-approved-manifest.json', 'utf8'));
  const ledger = JSON.parse(fs.readFileSync('../web/policies/versions.json', 'utf8'));
  const hosts = v.approvedComplianceHosts();
  const fetchHtml = async url => {
    v.approvedComplianceUrl(url, hosts);
    const r = await fetch(url, {redirect:'error', signal:AbortSignal.timeout(10000), headers:{Accept:'text/html, application/xhtml+xml'}});
    if (r.status !== 200 || !/^(text\/html|application\/xhtml\+xml)(?:;|$)/i.test(r.headers.get('content-type') || '')) throw new Error('Expected direct HTML 200: '+url);
    const bytes = Buffer.from(await r.arrayBuffer());
    if (!bytes.length || bytes.length > 2*1024*1024) throw new Error('Invalid HTML size');
    return bytes;
  };
  for (const doc of Object.values(input.payload.documents)) {
    const entry = ledger[new URL(doc.url).pathname.slice(1)];
    if (!entry || entry.version !== doc.version) throw new Error('Unapproved archive version: '+doc.url);
    const bytes = await fetchHtml(doc.url);
    const hash = crypto.createHash('sha256').update(bytes).digest('hex');
    if (hash !== entry.contentSha256) throw new Error('Hosted bytes differ from archive: '+doc.url);
    doc.contentSha256 = hash;
  }
  for (const url of [input.payload.contacts.grievance.complaintUrl, input.payload.account.deletionRequestUrl]) await fetchHtml(url);
  v.parseCompliancePublication(input, hosts);
  fs.writeFileSync('/tmp/olygo-approved-india-compliance.json', JSON.stringify(input, null, 2)+'\n', {flag:'wx'});
  console.log('Approved manifest passed schema and hosted-byte preflight. No database mutation.');
})().catch(e => { console.error(e.message); process.exitCode = 1; });
JS
```

In the owner-authorized Render service environment verify `COMPLIANCE_APPROVED_HOSTS=olygo.in`, `DATABASE_URL` and `DIRECT_URL` point to the intended database. Supply credentials privately via current operator environment, never put them in the manifest, command line or chat. After separate approval to publish, run from `chum-api`:

```sh
npm run compliance:config -- publish /tmp/olygo-approved-india-compliance.json
```

The publisher is the only mutation in this sequence; it independently verifies documents and immutable history and atomically activates the version. Then verify the active revision with authorized read-only SQL and public endpoints:

```sql
BEGIN READ ONLY;
SELECT market, "configVersion", "publishedAt"
FROM "ComplianceConfigRevision"
WHERE market = 'IN' AND "retiredAt" IS NULL;
ROLLBACK;
```

```sh
curl -i 'https://chum-api-hij6.onrender.com/health/ready'
curl -i 'https://chum-api-hij6.onrender.com/api/compliance/config?market=IN'
```

Expect one active `IN-1.0.0` revision, config 200 with `ETag`, valid URLs and age/acceptance requirements. Verify authenticated status and actual acceptance by signing in on Android using approved isolated accounts. Test private fields absent from cross-account JSON, city/manual/permission handling, Terms/Privacy UI and version evidence, eligibility, report/escalation, protective actions and production integrations. Re-run release and iOS parity checks before distribution. Previous migration verification was completed in the configured Supabase environment; do not reapply migrations blindly. No commands in this publication section have been executed during this review.
