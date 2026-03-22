---
name: typography-setup
description: Design and document a typographic scale for a Webflow site. Use when setting up a new project, refreshing brand typography, or standardizing an existing site's text styles.
---

# Typography Setup

Guide the user through designing a cohesive typographic system for their Webflow site — font selection, scale, line heights, and responsive behavior.

## Instructions

### Phase 1: Requirements Gathering
1. **Ask about brand personality**: Modern/minimal, editorial, playful, corporate, etc.
2. **Ask about constraints**:
   - Existing brand fonts (if any)
   - Google Fonts only, Adobe Fonts, or custom?
   - Monospace needed (code blocks, technical content)?
3. **Ask about content types**: Blog, portfolio, e-commerce, SaaS landing page, etc.

### Phase 2: Font Pairing Recommendations
4. **Suggest 3 font pairing options** based on brand personality:
   - Option A: Primary heading font + body font
   - Option B: Alternative pairing
   - Option C: Single-family system (using weights for hierarchy)
5. **For each option provide**:
   - Font names and sources (Google Fonts URL, Adobe Fonts name)
   - Visual personality description
   - Best suited for (content types)
   - Fallback stack

### Phase 3: Type Scale Design
6. **Define the scale**:
   - Base size: typically 16px or 18px
   - Scale ratio: Minor Third (1.2), Major Third (1.25), Perfect Fourth (1.333), or custom
   - Generate 6–8 steps: xs, sm, base, lg, xl, 2xl, 3xl, 4xl
7. **Map to semantic roles**:
   - Display / Hero heading
   - H1 – H4
   - Body (default, large, small)
   - Caption / Label
   - Code (if needed)
8. **Define line heights**: 1.1–1.2 for headings, 1.5–1.7 for body text.
9. **Define responsive behavior**: How sizes scale down at tablet and mobile.

### Phase 4: Documentation Output
10. **Generate a typography spec** the user can reference in Webflow:
    - CSS variable names (--font-size-xs, --font-size-sm, etc.)
    - Webflow text style names to create
    - Font weight assignments per level
11. **Webflow implementation guide**:
    - Where to add fonts (Project Settings > Fonts)
    - How to create Global Text Styles in Webflow Designer
    - Recommended class naming conventions

## Examples

**User prompt:**
```
Help me set up typography for a SaaS landing page. Modern and minimal feel.
```

**Response:**
```
Typography Setup: SaaS Landing Page

Recommended Pairing: Inter (headings + body)
Single-family approach for maximum consistency.

Type Scale (base: 16px, ratio: Major Third 1.25):
┌─────────┬────────┬────────────────────────────┐
│ Step    │ Size   │ Semantic Role               │
├─────────┼────────┼────────────────────────────┤
│ 4xl     │ 61px   │ Display / Hero              │
│ 3xl     │ 49px   │ H1                          │
│ 2xl     │ 39px   │ H2                          │
│ xl      │ 31px   │ H3                          │
│ lg      │ 25px   │ H4                          │
│ base    │ 16px   │ Body                        │
│ sm      │ 14px   │ Body Small / Caption        │
│ xs      │ 12px   │ Label / Overline            │
└─────────┴────────┴────────────────────────────┘

Line Heights:
- Headings (4xl–lg): 1.1
- Body base: 1.6
- Body small/caption: 1.4

Font Weights:
- Display, H1, H2: 700 (Bold)
- H3, H4: 600 (SemiBold)
- Body: 400 (Regular)
- Labels/Overlines: 500 (Medium), uppercase, letter-spacing: 0.08em

CSS Variables to add to Webflow's global styles:
--font-size-xs: 0.75rem
--font-size-sm: 0.875rem
--font-size-base: 1rem
--font-size-lg: 1.5625rem
--font-size-xl: 1.9375rem
--font-size-2xl: 2.4375rem
--font-size-3xl: 3.0625rem
--font-size-4xl: 3.8125rem

Webflow Text Styles to create:
1. Display — Inter 700, 61px/1.1
2. Heading 1 — Inter 700, 49px/1.1
3. Heading 2 — Inter 700, 39px/1.1
4. Heading 3 — Inter 600, 31px/1.2
5. Heading 4 — Inter 600, 25px/1.2
6. Body — Inter 400, 16px/1.6
7. Body Small — Inter 400, 14px/1.4
8. Caption — Inter 500, 12px/1.4, uppercase

Shall I generate the responsive scale for tablet and mobile too?
```

## Guidelines

- **Always recommend Google Fonts** unless user specifies otherwise (free, reliable CDN).
- **Limit to 2 font families max** — performance and visual cohesion.
- **Include fallback stacks**: system-ui, -apple-system, sans-serif for web-safe fallback.
- **Responsive scaling**: Mobile sizes typically 80–85% of desktop for large headings.
- **Accessibility**: Minimum 16px for body text; never go below 12px for any readable text.
- **Performance note**: Limit font weight variants to 3–4 to minimize load time.
