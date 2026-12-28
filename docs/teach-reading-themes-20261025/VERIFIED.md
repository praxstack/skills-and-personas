# Reading-theme verification

Teacher 1.3.0 and Teach Pro Max 3.1.0 make HTML the default for substantive lessons and add a portable reading-theme helper to Teacher. The full paired installation exposes the new build path. Max's preserved standalone compatibility engine remains usable and does not contain this new helper.

The picker offers five dark palettes, Graphite, Slate, Forest, Mocha and Indigo, and five night palettes, Midnight, Amber, Ember, Moss and Plum. Original restores the page's previous presentation. Selection follows local HTML course links through a URL parameter, with no theme-owned browser storage, cookies or network requests. Video and image pixels retain their original colors; inline SVG uses the page palette.

## Executed checks

The capability and fixtures were checked through source commits `9315af5` and `03c4f90`, including standards-mode, export-panel, SVG-link and course-control regressions. Existing historical test sources and release gates were preserved.

- Sixteen Python tests passed, covering injection, byte-idempotence, in-place output, document/CSP/charset preservation, palette structure, token coverage, nine prolog/doctype cases, both charset declaration forms, a valueless `http-equiv`, inert template contents, authored marker text, source shown in text-only elements and an interrupted write.
- Real Chromium checked all ten palettes under both device color schemes, direct offline files, reload, URL/query/hash preservation, local and dynamic link propagation, inline SVG colors with unchanged path geometry, typography, native radio arrows, modal focus containment, Escape/Done focus return, reduced motion and 390px layout. Existing CSP blocking remained effective.
- Measured minimum text contrast was 7.465:1 against page and panel colors. Border contrast was at least 3.275:1; semantic diagram colors against their soft fills were at least 4.829:1. Initial palette values did not need adjustment.
- The actual unchanged HTML video export template reproduced a 1.010:1 light-system note-panel contrast when `--wash` was missing. The mapper includes that token; note, caption and selected-chapter panels then passed across all ten palettes and both device schemes, with a minimum measured contrast of 10.936:1. Light print/reset checks also passed.
- Authored and dynamically inserted SVG links were checked with a bounded write watchdog; updates settle without an observer loop. Actual notebook/course primary links preserve their contrasting foreground across palettes, schemes, focus and hover, with a minimum observed ratio of 8.715:1. Eighteen separator/CSP cases preserve parser offsets and blocking policy; the Unicode file fixture uses explicit UTF-8.
- Actual CLI runs preserve authored CRLF and lone-CR UTF-8 bytes, including separate-output and in-place runs. Repeated invocation is byte-idempotent. Skill instructions resolve the helper independently of the current working directory and keep generated lessons in the project; the Node export fixture decodes UTF-8 explicitly.
- Links keep their authored `href` until a palette is picked, and Original restores it exactly. The course page check passes 26 of 26 with the picker embedded in the base-rates example. A link styled as a button keeps its own text color in all ten palettes.
- All ten desktop views and a phone view were inspected. Representative captures are below.
- Existing Teacher core tests passed, 74 tests with two optional site-fixture skips in the provisioned runtime. The unchanged distribution verifier matched all 759 embedded compatibility files. These checks do not hash or certify the new wrapper, and no release manifest lists it yet.

Run from the repository with provisioned Playwright/Chromium and the usual visual-QA environment:

```sh
python3 skills/teacher/scripts/tests/test_reading_themes.py -v
node skills/teacher/scripts/tests/test_reading_themes_browser.mjs /path/to/evidence
python3 skills/teacher/scripts/tests/test_teacher.py -v
python3 skills/teach-pro-max/scripts/verify_distribution.py
```

## Representative views

[Graphite desktop](images/graphite-desktop.png), [Amber desktop](images/amber-desktop.png), [Plum phone](images/plum-mobile.png).

## Scope

The helper is for reviewed authored HTML, not untrusted-content sanitization. It preserves CSP rather than weakening a blocking host policy. Hard-coded third-party styles and rendered media do not automatically adopt these colors. Course-specific integration and artifact checks belong with each generated course. Contrast and browser checks do not establish universal accessibility, subjective comfort or improved human learning.
