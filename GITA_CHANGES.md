# Bhagavad Gita Verses — What Changed & How

This fork replaces the app's original Bible / LDS scripture verses with **English Bhagavad Gita verses** while keeping the exact same architecture, loading behavior, daily rotation, and block/urge-help selection logic.

---

## How Verses Work in the App

1. **Bundled JSON asset:** `app/src/main/assets/scriptures.json` stores an array of verses with this schema:
   ```json
   {
     "ref": "Bhagavad Gita 2:47",
     "text": "You have a right to action alone, never to its fruits...",
     "url": "https://www.holy-bhagavad-gita.org/chapter/2/verse/47/",
     "struggle": false
   }
   ```
2. **Startup loading & selection:** `app/src/main/java/com/noxxx/guard/recovery/Scriptures.kt` loads `scriptures.json` at startup into a `StateFlow<List<Passage>>`:
   - `Scriptures.forDay(date, list)` deterministically selects one verse per day (`epochDay % list.size`), cycling through all 73 verses.
   - `Scriptures.forStruggle(not, list)` randomly selects a verse with `"struggle": true` (avoiding repeating the previous verse when possible).
3. **Every screen that displays a verse:**
   - **Home screen (Today tab):** `TodayScripture()` in `app/src/main/java/com/noxxx/guard/ui/Redesign.kt` (called from `HomeScreen.kt`) displays the daily Bhagavad Gita verse and a **"Read in Gita"** button.
   - **Block screen / overlay:** `BlockScreen()` in `app/src/main/java/com/noxxx/guard/ui/BlockScreen.kt` displays a struggle Bhagavad Gita verse using `PassageView` with a **"Read in Gita"** button.
   - **Urge-help dialog:** `StruggleDialog()` in `app/src/main/java/com/noxxx/guard/ui/RecoveryUi.kt` displays a struggle Bhagavad Gita verse using `PassageView` with **"Read in Gita"** and **"Another verse"** buttons.

---

## What Changed

| File | Change |
| --- | --- |
| `scripts/build-scriptures.py` | Replaced the external `bcbooks/scriptures-json` Bible/LDS builder with a self-contained script containing **73 curated English Bhagavad Gita verses** (**37** marked `struggle: true` for overcoming desire/lust/anger/delusion and steadying the mind, **36** for daily wisdom, equanimity, hope, and devotion). Each verse links to `https://www.holy-bhagavad-gita.org/chapter/<chapter>/verse/<verse>/`. |
| `app/src/main/assets/scriptures.json` | Regenerated from `scripts/build-scriptures.py` with all 73 English Bhagavad Gita verses. |
| `app/src/main/java/com/noxxx/guard/recovery/Scriptures.kt` | Updated KDoc comment on `Passage` to reflect Bhagavad Gita verses. |
| `app/src/main/java/com/noxxx/guard/ui/Redesign.kt` | Updated the `TodayScripture()` button label from `"Read in Gospel Library"` to `"Read in Gita"`. |
| `app/src/main/java/com/noxxx/guard/ui/RecoveryUi.kt` | Updated `openLink()` comment and `PassageView()` button label to `"Read in Gita"`. Updated `StruggleDialog()` to observe `Scriptures.passages` so a Gita verse appears even if the dialog opens before background loading finishes. |
| `app/src/main/java/com/noxxx/guard/ui/BlockScreen.kt` | Updated `BlockScreen()` to observe `Scriptures.passages` via `collectAsState()` so a Gita verse appears reliably even if the block overlay opens before background loading finishes. |
| `app/src/test/java/com/noxxx/guard/recovery/RecoveryTest.kt` | Updated `bundledScripturesAreComplete` URL prefix assertion to `https://www.holy-bhagavad-gita.org/chapter/`. |
| `README.md` | Updated the **Today's scripture** bullet to describe the English Bhagavad Gita verses and `holy-bhagavad-gita.org` links. |
| `GITA_CHANGES.md` | Added this changelog and guide. |

---

## How to Customize or Add More Verses

1. Open `scripts/build-scriptures.py`.
2. Add, edit, or remove tuples in `VERSES`:
   ```python
   (chapter, verse, "English translation text.", True_or_False_for_struggle)
   ```
3. Run the generator from the repository root:
   ```bash
   python3 scripts/build-scriptures.py
   ```
   This rewrites `app/src/main/assets/scriptures.json` with zero external dependencies.
4. Keep at least **50 total verses** and **20 with `struggle: true`** to satisfy `RecoveryTest.bundledScripturesAreComplete`.

---

## Verification

- Regenerated `app/src/main/assets/scriptures.json` using `python3 scripts/build-scriptures.py` (`73` unique verses, `37` marked `struggle: true`, `36` daily).
- Validated every entry has exact keys (`ref`, `text`, `url`, `struggle`), non-empty English text, unique `Bhagavad Gita <chapter>:<verse>` references, and valid `https://www.holy-bhagavad-gita.org/chapter/` URLs.
- To run the Android unit test locally:
  ```bash
  ./gradlew testDebugUnitTest --tests "com.noxxx.guard.recovery.RecoveryTest"
  ```
