---
name: color-palette-manager
description: Design, audit, and document a color palette for a Webflow site. Use when building a new color system, checking accessibility contrast ratios, or cleaning up color inconsistencies across a site.
---

# Color Palette Manager

Design or refine a structured color system for a Webflow site — including brand colors, semantic colors, neutrals, and WCAG contrast validation.

## Instructions

### Phase 1: Requirements Gathering
1. **Determine mode**: Is the user creating a new palette, auditing an existing one, or extending one?
2. **Ask for brand colors**: Primary brand hex (if any). If none, ask for brand personality keywords (bold, calm, professional, playful, etc.).
3. **Ask about dark mode**: Should the palette support both light and dark themes?
4. **Ask about color accessibility target**: WCAG AA (minimum) or WCAG AAA (enhanced)?

### Phase 2: Palette Generation / Audit
5. **For new palettes**:
   - Generate a primary color scale (50–950, 10 steps) from the brand color
   - Suggest complementary secondary and accent colors
   - Define neutral/gray scale
   - Define semantic colors: success (green), warning (amber), error (red), info (blue)
6. **For audits**:
   - List all colors in use across the site
   - Identify one-off colors not on the palette
   - Flag colors with duplicate purposes

### Phase 3: Accessibility Validation
7. **Check contrast ratios** for all text-on-background combinations:
   - WCAG AA: 4.5:1 for normal text, 3:1 for large text (18px+ or 14px+ bold)
   - WCAG AAA: 7:1 for normal text, 4.5:1 for large text
8. **Flag failures** with the specific color pair and current/required ratio.
9. **Suggest fixes**: Darker/lighter alternatives that pass.

### Phase 4: Documentation
10. **Generate color system spec**:
    - CSS custom property names (--color-primary-500, --color-success, etc.)
    - Webflow variable names to create in the Designer
    - Usage guidelines (when to use each color)
11. **Dark mode tokens** (if requested):
    - Semantic token mapping (--color-surface, --color-text, etc.)
    - Light and dark values for each token

## Examples

**User prompt:**
```
Create a color palette for my SaaS product. Brand color is #4F46E5 (indigo).
```

**Response:**
```
Color Palette: Indigo SaaS

Primary Scale (Indigo):
┌──────┬─────────┬─────────────────────┐
│ Step │ Hex     │ Use                 │
├──────┼─────────┼─────────────────────┤
│  50  │ #EEF2FF │ Subtle backgrounds  │
│ 100  │ #E0E7FF │ Hover states        │
│ 200  │ #C7D2FE │ Disabled states     │
│ 300  │ #A5B4FC │ Decorative          │
│ 400  │ #818CF8 │ Secondary actions   │
│ 500  │ #6366F1 │ Brand accent        │
│ 600  │ #4F46E5 │ Primary (your brand)│
│ 700  │ #4338CA │ Hover on primary    │
│ 800  │ #3730A3 │ Active/pressed      │
│ 900  │ #312E81 │ Dark backgrounds    │
│ 950  │ #1E1B4B │ Deep dark           │
└──────┴─────────┴─────────────────────┘

Semantic Colors:
- Success: #16A34A (green-600)
- Warning: #D97706 (amber-600)
- Error:   #DC2626 (red-600)
- Info:    #2563EB (blue-600)

Neutrals (Gray):
- 50/#F9FAFB  100/#F3F4F6  200/#E5E7EB  300/#D1D5DB
- 400/#9CA3AF  500/#6B7280  600/#4B5563  700/#374151
- 800/#1F2937  900/#111827  950/#030712

Contrast Check (white text on primary):
✅ Primary-600 (#4F46E5): 5.1:1 — passes AA
✅ Primary-700 (#4338CA): 6.8:1 — passes AA + AAA
⚠️  Primary-500 (#6366F1): 3.9:1 — fails AA for normal text

Webflow CSS Variables to create:
--color-primary: #4F46E5
--color-primary-hover: #4338CA
--color-primary-subtle: #EEF2FF
--color-success: #16A34A
--color-warning: #D97706
--color-error: #DC2626
--color-text: #111827
--color-text-muted: #6B7280
--color-surface: #FFFFFF
--color-border: #E5E7EB

Would you like the dark mode token mapping too?
```

## Guidelines

- **WCAG AA is the minimum** for any production site. Flag any failures clearly.
- **Limit interactive palette to 2–3 colors**: Primary, secondary (optional), accent (optional). Too many brand colors creates visual noise.
- **CSS variable naming convention**: Use semantic names for usage tokens (--color-text, --color-surface) and scale names for raw values (--color-indigo-600).
- **Neutral grays**: Always include a full neutral scale — it's the backbone of most UI work.
- **Never recommend pure black (#000000) or pure white (#FFFFFF)** as primary text/background — slightly off-white (#F9FAFB) and near-black (#111827) look more refined.
- **Color blindness**: Note if primary and error colors are too similar (red-green issues).
