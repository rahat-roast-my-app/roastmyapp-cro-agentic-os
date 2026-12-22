# Spec: RMA-FA4-01

Made up (see `../../README.md`).

| Arm | Weight | What the user sees |
|---|---|---|
| control | 50% | J08 paywall, headline by trip type; monthly pre-selected, annual second, annual shown as its yearly price |
| b | 50% | J08 paywall, headline by trip type; annual pre-selected and first, shown as its price per month; monthly second |

- Placement: `onboarding_complete`. Audience: `platform == iOS and country == US and app_version >= 3.2 and new_user == true`.
- Events: `paywall_open`, `trial_start` (carries `plan`), both existing, in both arms.
- Build: plan order and default in the paywall tool; the per-month price is computed by the paywall tool from the
  store price, so every storefront shows its own.
