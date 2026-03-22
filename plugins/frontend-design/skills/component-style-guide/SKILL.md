---
name: component-style-guide
description: Generate a component style guide for a Webflow site documenting buttons, forms, cards, navigation, and other UI patterns. Use for team onboarding, design handoff, or establishing consistent component standards.
---

# Component Style Guide

Document and standardize UI component patterns for a Webflow site — generating a living style guide covering all reusable interface elements.

## Instructions

### Phase 1: Discovery
1. **Identify site**: Ask for the target site.
2. **Fetch pages**: Use Webflow MCP's `data_pages_tool` with action `list_pages`.
3. **Ask about components to document**:
   - Buttons (all variants)
   - Form elements (inputs, selects, checkboxes, radios)
   - Cards and content blocks
   - Navigation (header, footer, breadcrumbs)
   - Badges, tags, chips
   - Alerts and notifications
   - All components (full style guide)

### Phase 2: Component Inventory
4. **For each component category, document**:
   - Variants (primary, secondary, ghost, danger, etc.)
   - States (default, hover, focus, active, disabled, loading)
   - Sizes (sm, md, lg if applicable)
   - Webflow class names used
   - CSS properties (color, border, border-radius, padding, font)

### Phase 3: Consistency Analysis
5. **Detect inconsistencies**:
   - Same component type with different styles on different pages
   - Missing states (e.g., no focus ring on interactive elements)
   - Non-semantic HTML usage (div used instead of button)
6. **Identify missing variants**:
   - Common patterns not yet built
   - Accessibility gaps (no visible focus states)

### Phase 4: Style Guide Generation
7. **Generate structured documentation** for each component:
   - Name and description
   - When to use (and when NOT to use)
   - Variants with visual specs
   - Accessibility notes
   - Webflow implementation notes (class names, interactions)
8. **Generate Webflow class naming conventions**:
   - BEM-style: `.button`, `.button--primary`, `.button--sm`
   - Or Webflow-native style: `btn`, `btn-primary`, `btn-sm`
9. **Offer export format**: Markdown (for docs), JSON (for design tokens), or plain text.

## Examples

**User prompt:**
```
Generate a style guide for my site's button components.
```

**Response:**
```
Component Style Guide: Buttons

Button Component
Used for primary user actions, form submissions, and navigation triggers.
Never use a <div> or <span> for buttons — always use <a> or <button>.

Variants:
┌──────────────┬──────────────┬──────────────────────────────────────┐
│ Variant      │ Use case     │ Webflow class                        │
├──────────────┼──────────────┼──────────────────────────────────────┤
│ Primary      │ Main CTA     │ btn btn-primary                      │
│ Secondary    │ Alt action   │ btn btn-secondary                    │
│ Ghost        │ Low priority │ btn btn-ghost                        │
│ Danger       │ Destructive  │ btn btn-danger                       │
│ Link         │ Inline nav   │ btn btn-link                         │
└──────────────┴──────────────┴──────────────────────────────────────┘

Sizes:
- Small: 12px font, 6px/12px padding, min-height 32px
- Medium (default): 14px font, 8px/16px padding, min-height 40px
- Large: 16px font, 10px/20px padding, min-height 48px

States (all variants):
- Default: base styles
- Hover: 10% darker background, cursor: pointer
- Focus: 2px solid offset ring (#4F46E5 / brand color), outline-offset: 2px
- Active: 15% darker, slight scale(0.98)
- Disabled: 40% opacity, cursor: not-allowed, pointer-events: none
- Loading: spinner icon replaces label, disabled state

Issues Found:
⚠️  No visible focus ring on Ghost variant — add focus styles for keyboard users
🔴  Danger variant missing from site — add for delete/destructive actions
💡  Consider adding an Icon Button variant for icon-only actions (with aria-label)

Accessibility Requirements:
- All buttons must have visible focus indicators
- Icon-only buttons must have aria-label
- Disabled buttons should use aria-disabled="true" (not HTML disabled attr) to remain focusable
- Loading state should announce to screen readers via aria-live

Webflow Implementation:
1. Create combo class structure: base .btn + variant .btn-primary
2. Set Interactions for hover/focus states (or use CSS via Embed)
3. For focus rings: add :focus-visible styles in global Custom CSS
```

## Guidelines

- **Document the "why"**: Include usage guidance, not just visual specs.
- **Accessibility is non-negotiable**: Every interactive component needs keyboard and screen reader guidance.
- **Focus states are required**: WCAG 2.1 SC 2.4.7 — any keyboard-focusable element must have a visible focus indicator.
- **Webflow class naming**: Recommend a consistent convention and apply it throughout the guide.
- **Read-only skill**: Documents existing components or proposes new ones. Does not modify the site directly.
- **Keep specs precise**: Include exact pixel values, hex colors, and border-radius — vague descriptions like "slightly rounded" are not actionable.
