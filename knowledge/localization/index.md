# knowledge/localization/

**Purpose:** reusable localization/internationalization (l10n/i18n) standards, used by Design Review, Test
Case Generation, and a future Localization plugin. `scope: framework`. **Retrieval tags:** l10n, i18n, rtl,
text-expansion, locale, formatting. **Status:** seeded.

## Seed standards
- **std-text-expansion** — layouts survive text expansion (German/Finnish ~+30–40%) without truncation/overlap; verify with pseudo-localization.
- **std-rtl** — RTL locales (Arabic/Hebrew) mirror layout, alignment, icons, and gestures correctly.
- **std-locale-formatting** — dates, times, numbers, currencies, and units follow the active locale, not a hardcoded format.
- **std-no-concatenation** — no string concatenation to build sentences; use full localized templates with placeholders (grammar/word-order differs per language).
- **std-translation-completeness** — no untranslated keys or raw i18n keys shown to users; missing translations fall back gracefully.
- **std-encoding** — full Unicode support; emoji, diacritics, and non-Latin scripts render and input correctly.
