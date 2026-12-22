# Superwall adapter: variant-qa

How each stage of `SKILL.md` is done for a variant built in Superwall. Tool names are the Superwall MCP's (CLI 2.8.1 as MCP,
read 19 Dec 2026). Everything here is read-only or runs on drafts and previews: QA changes nothing live.

## 1. Scope

- `paywalls_get` on the variant: id, `version`, `status`, `products`, `presentation_style`, `headless` (code-first or
  editor). `paywalls_versions` lists versions; write the one QA'd into `qa-<variant>.md`.

## 2-3. Worst-case content and device matrix

Three ways to render, pick by where the session runs:

- **Rendered previews (works from a cloud session):** generic `get` on `/v2/paywalls/{id}/preview-images` with query
  `locale` (the longest one), `country` (for the longest price format), `intro=eligible|ineligible`. It returns images
  per page once the paywall has a published document (`status: "unpublished"` otherwise). Previews show one render
  size, so they cover W1-W4 and L1-L2, not the device rows.
- **Editor paywalls on a team computer:** the editor's `get_screenshot` (Superwall's `superwall-editor` skill; attach first,
  run `tools`), and its device preview. Not from a cloud session: the editor needs the CLI and a browser on a computer.
- **Code-first surfaces:** `superwall dev` opens a studio with device presets (iPhone SE, 320 wide, island iPhones,
  Pixel, Galaxy, iPads, desktop, landscape), a locale switch and both schemes. Superwall's `mobile-design/references/responsive.md`
  calls its verification matrix the hand-off check: light, dark, longest locale, configured presentation, trial toggle,
  across every preset. Whether surfaces run under the Flutter SDK is unconfirmed as of 19 Dec 2026.
- **On a real phone (P12):** `post` to `/v2/paywalls/{id}/preview-token` gives a short-lived deep link that opens the
  paywall in the app's debugger; the app must handle deep links (`handleDeepLink`).

## 4. Store states

- Eligibility: preview-images with `intro=eligible` and `intro=ineligible`; on device, a sandbox account that has and
  has not used the trial. In the editor, the branch reads `products.hasIntroductoryOffer`.
- Products failed: on device, a sandbox account in a country where a product is not available, or the product id
  temporarily unset on a **duplicate** (never on the live paywall).
- Already subscribed: Superwall filters subscribed users through the campaign's entitlement rules; read the audience with
  `campaigns_get` and confirm the entitlement condition. A variant not yet attached is checked again by `experiment-launch`.

## 5. Events

Superwall's SDK events: `trigger_fire`, `paywall_open`, `paywall_close`, `paywall_decline`, `transaction_start`,
`transaction_complete`, `transaction_abandon`, `transaction_fail`, `transaction_restore`, `survey_response` (Superwall's
`data-analytics.md`). For a test user:

- `users_get` / `users_events` on the tester's app user id: the events in order with their properties (`paywallId`,
  `experimentId`, `variantId`, `placement`). Paste them into E1-E3.
- `users_attributes`: the stored answers and their values (E4).
- The app's own delegate logs (`handleSuperwallEvent`) if the client's developer can share them.

Use a sandbox purchase; production revenue filters exclude sandbox (`isSandbox = 0` in Superwall's SQL).

## 6-7. Accessibility and localization

Nothing in Superwall's API checks these. Use the device's VoiceOver / TalkBack, the reduced-motion setting and
`scripts/qa_gate.py --contrast` on the colours from the editor's styles or the surface's tokens. Locales: the editor's
localization view, or the surface's message catalog and the studio's locale switch.

## 8-9. Pre-ship audit and verdict

The 12 rows are Superwall's `mobile-design` pre-ship audit, adapted (see `references/checklist.md`). Write the verdict;
`experiment-launch` reads it before `paywalls_publish` and before the variant is added to an audience.
