---
name: design-system-audit
description: Audit a Webflow site's design system for consistency in typography, colors, spacing, and component patterns. Use for design reviews, onboarding new team members, or identifying design debt before a redesign.
---

# Design System Audit

Comprehensive audit of a Webflow site's design system — analyzing typography hierarchy, color usage, spacing consistency, and reusable component patterns.

## Instructions

### Phase 1: Discovery
1. **Identify site**: Ask for the target site if not provided.
2. **Fetch site details**: Use Webflow MCP's `data_sites_tool` with action `get_site`.
3. **Ask audit scope**: Confirm which areas to audit:
   - Typography (fonts, sizes, line heights, weights)
   - Color system (palette, usage, contrast)
   - Spacing & layout (grid, margins, padding)
   - Component patterns (buttons, cards, forms, nav)
   - All of the above (full audit)

### Phase 2: Typography Analysis
4. **List pages**: Use Webflow MCP's `data_pages_tool` with action `list_pages`.
5. **Analyze typography**:
   - Heading hierarchy (H1–H6 usage)
   - Body text sizes and line heights
   - Font families in use (serif/sans-serif/monospace)
   - Weight variations (regular, medium, bold)
   - Inconsistencies (same semantic level, different styles)

### Phase 3: Color Analysis
6. **Identify color palette**:
   - Primary, secondary, accent colors
   - Neutral/grayscale range
   - Semantic colors (success, warning, error, info)
   - Background and surface colors
7. **Check contrast ratios**: Flag combinations below WCAG AA (4.5:1 for text, 3:1 for large text).
8. **Detect color drift**: Colors used outside the defined palette.

### Phase 4: Spacing & Layout Analysis
9. **Review spacing system**:
   - Base unit (4px, 8px, etc.)
   - Scale consistency (multiples of base unit)
   - Margin/padding patterns
10. **Grid system**:
    - Column count and gutters
    - Breakpoint definitions (mobile, tablet, desktop)
    - Max-width containers

### Phase 5: Component Patterns
11. **Identify reusable components**:
    - Buttons (variants: primary, secondary, ghost, danger)
    - Cards and content blocks
    - Form elements (inputs, labels, errors)
    - Navigation patterns
    - Modals and overlays
12. **Detect inconsistencies**:
    - Similar components with different styles
    - Missing hover/focus/active states
    - Non-standard interactive patterns

### Phase 6: Report & Recommendations
13. **Generate design system score** (0–100).
14. **List issues by severity**: Critical, Warning, Suggestion.
15. **Provide actionable recommendations**.
16. **Offer export** in Markdown or JSON.

## Examples

**User prompt:**
```
Audit the design system for my Webflow site.
```

**Response:**
```
Design System Audit: My Portfolio Site

Design System Score: 72/100

Typography
✅ Clear H1–H3 hierarchy
⚠️  4 instances of body text at non-standard sizes (13px, 17px)
⚠️  2 font families detected (Inter + Roboto) — consider consolidating

Color System
✅ Primary palette well-defined (5 colors)
🔴 3 color combinations fail WCAG AA contrast (white on #6B7280)
⚠️  7 one-off hex values outside the palette

Spacing
✅ 8px base unit used consistently in most sections
⚠️  3 sections use arbitrary padding (13px, 22px, 37px)

Components
✅ Button variants: primary, secondary, ghost
⚠️  Cards have 2 different border-radius values (8px and 12px)
💡  Add a danger button variant for destructive actions

Recommendations:
1. Consolidate to a single font family
2. Fix contrast ratios on gray text
3. Clean up one-off color values into CSS variables
4. Standardize border-radius to 8px across all cards

Export this report? (markdown/json/no)
```

## Guidelines

- **Read-only**: No site modifications. Safe to run anytime.
- **WCAG standards**: Reference WCAG 2.1 AA as baseline for accessibility.
- **Prioritize actionable output**: Every issue should have a clear fix.
- **Score breakdown**:
  - Typography consistency: 25 points
  - Color system quality: 25 points
  - Spacing consistency: 25 points
  - Component pattern quality: 25 points
- **Issue severity**:
  - 🔴 Critical: Accessibility failures, broken hierarchy
  - ⚠️ Warning: Inconsistencies, one-off values
  - 💡 Suggestion: Enhancements, missing variants
