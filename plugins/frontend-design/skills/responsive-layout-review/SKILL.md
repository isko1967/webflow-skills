---
name: responsive-layout-review
description: Review and improve the responsive layout of a Webflow site across breakpoints. Use when auditing mobile/tablet experience, fixing layout issues, or setting up a responsive grid system from scratch.
---

# Responsive Layout Review

Analyze and improve the responsive behavior of a Webflow site — breakpoints, grid structure, spacing, and component adaptation across screen sizes.

## Instructions

### Phase 1: Scope & Discovery
1. **Identify site**: Ask for target site if not provided.
2. **Fetch pages**: Use Webflow MCP's `data_pages_tool` with action `list_pages`.
3. **Ask review focus**:
   - Full site responsive review
   - Specific page(s) only
   - Grid and layout system only
   - Typography responsiveness only
   - Navigation responsiveness only

### Phase 2: Breakpoint Analysis
4. **Document current breakpoints**:
   - Webflow defaults: 1920px (Desktop large), 1280px (Desktop), 991px (Tablet), 767px (Mobile landscape), 478px (Mobile portrait)
   - Custom breakpoints (if any)
5. **Identify content breakpoints**: Where does content actually need to change vs. arbitrary device breakpoints?
6. **Check for breakpoint gaps**: Content that breaks between defined breakpoints.

### Phase 3: Grid & Layout Review
7. **Document grid system**:
   - Column count at each breakpoint
   - Gutter sizes
   - Max-width container
   - Margin/padding on edges (safe areas)
8. **Check layout patterns**:
   - Multi-column → single-column transitions
   - Sidebar collapse behavior
   - Hero section stacking
   - Card grid reflow (3-col → 2-col → 1-col)
9. **Flag layout issues**:
   - Content overflow (horizontal scroll)
   - Colliding elements at intermediate sizes
   - Too-small touch targets (< 44×44px)
   - Text truncation or overflow

### Phase 4: Component Responsiveness
10. **Navigation**:
    - Hamburger menu implementation
    - Mobile nav accessibility (keyboard, focus trapping)
    - Logo sizing across breakpoints
11. **Typography**:
    - Heading size reduction at mobile (target: 70–80% of desktop)
    - Line length (characters per line) at each breakpoint (optimal: 55–75 chars)
    - Font size minimums (16px for body)
12. **Images & Media**:
    - Fluid images (100% width in containers)
    - Aspect ratio preservation
    - Hero image cropping behavior

### Phase 5: Report & Recommendations
13. **Responsive score per breakpoint** (tablet / mobile landscape / mobile portrait).
14. **Issue list by severity**.
15. **Implementation notes**: Webflow-specific fixes (breakpoint overrides, flexbox settings, etc.).

## Examples

**User prompt:**
```
Review the responsive layout of my site.
```

**Response:**
```
Responsive Layout Review: My Site

Overall Responsive Score: 78/100

Desktop (1280px): 95/100 ✅
Tablet (991px): 80/100 ⚠️
Mobile (478px): 62/100 🔴

Issues Found:

🔴 Mobile — Horizontal overflow on /pricing page
   Hero section has min-width: 900px on inner container
   Fix: Remove min-width or set max-width: 100%

🔴 Mobile — Touch targets too small in footer nav
   Links are 28×28px (minimum should be 44×44px)
   Fix: Add padding: 8px 12px to footer links

⚠️  Tablet — 3-column card grid doesn't reflow at 991px
   Cards become very narrow (< 200px each)
   Fix: Change grid to 2 columns at tablet breakpoint

⚠️  Mobile — H1 font size only drops from 61px to 49px
   Recommend reducing to 36–40px on mobile portrait
   Fix: Add mobile breakpoint override for heading styles

⚠️  Tablet/Mobile — Hamburger menu not keyboard accessible
   Focus doesn't enter mobile nav overlay when open
   Fix: Add focus-trap and aria-expanded to nav toggle

💡  All breakpoints — No max-width on body text paragraphs
   Lines exceed 90+ characters on wide screens
   Suggestion: Add max-width: 65ch to prose containers

Recommended fixes prioritized:
1. Fix horizontal overflow (critical UX break)
2. Increase touch targets in footer
3. Fix card grid reflow at tablet
4. Adjust heading sizes for mobile
5. Improve hamburger menu accessibility
```

## Guidelines

- **Mobile-first perspective**: Even if the site was built desktop-first, evaluate from the mobile user's perspective.
- **Touch targets**: Minimum 44×44px per Apple HIG and Google Material guidelines.
- **Line length**: 55–75 characters per line for optimal readability (use `max-width: 65ch` on prose).
- **Webflow breakpoints are cascading**: Changes at Desktop apply down unless overridden. Always note which breakpoint a fix should be applied at.
- **No modification without confirmation**: This is a review skill. Propose fixes but do not apply them without explicit user approval.
- **Performance note**: Flag oversized images at mobile that should be using Webflow's responsive image settings.
