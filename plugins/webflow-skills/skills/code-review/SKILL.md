---
name: code-review
description: Review Webflow custom code, embed scripts, CSS overrides, and code components for quality, security, and performance. Use when auditing custom code blocks, reviewing before publishing, checking for unsafe scripts, or validating code components before deployment.
---

# Code Review

Review Webflow custom code — embed scripts, CSS overrides, page-level `<head>`/`<body>` code, and code components — for correctness, security, performance, and Webflow best practices.

## When to Use This Skill

**Use when:**
- User wants to review custom code before publishing a Webflow site
- Auditing site-wide or page-level `<head>`/`<body>` code blocks
- Checking embed elements for security or performance issues
- Reviewing CSS overrides for conflicts with Webflow's generated styles
- Validating code component `.webflow.tsx` files before deployment

**Do NOT use when:**
- Auditing CMS content or site structure (use site-audit instead)
- Checking broken links (use link-checker instead)
- Publishing changes (use safe-publish instead)
- Scaffolding new code components (use component-scaffold instead)

## Instructions

### Phase 1: Discovery

1. **Identify code locations**: Ask the user what code to review. Options:
   - Site-wide custom code (`<head>` / `<body>` in Site Settings)
   - Page-level custom code on specific pages
   - HTML embed elements in the Designer canvas
   - Code component `.webflow.tsx` files
   - CSS override blocks

2. **Gather the code**: Ask the user to paste the code or provide file paths.

3. **Understand intent**: Ask:
   - What is this code supposed to do?
   - Are there any specific concerns (performance, security, browser support)?
   - Is this site-wide or page-specific?

### Phase 2: Security Review

4. **Check for common security issues**:

   | Issue | Severity | What to Look For |
   |-------|----------|-----------------|
   | Inline script injection | Critical | `document.write()`, `eval()`, `innerHTML` set from user data |
   | Untrusted third-party scripts | High | CDN URLs not from trusted vendors |
   | Exposed API keys or secrets | Critical | Hardcoded tokens, keys, credentials in JS |
   | XSS vectors | High | Unescaped user input inserted into DOM |
   | Mixed content | Medium | `http://` resource loads on `https://` sites |
   | Overly broad CORS or CSP bypass | Medium | Wildcard origins, `unsafe-inline` |

5. **Flag each issue** with severity and a specific fix recommendation.

### Phase 3: Performance Review

6. **Check for performance anti-patterns**:

   | Anti-Pattern | Impact | Recommendation |
   |-------------|--------|----------------|
   | Render-blocking scripts in `<head>` | High | Add `defer` or `async` attribute |
   | Large inline scripts (>10 KB) | Medium | Move to external file, load async |
   | Polling or `setInterval` without cleanup | Medium | Use event listeners or MutationObserver |
   | Loading duplicate libraries | High | Check if Webflow already includes (e.g., jQuery) |
   | Layout thrashing (forced reflows) | Medium | Batch DOM reads/writes |
   | Missing `will-change` for animations | Low | Add `will-change: transform` for animated elements |

7. **Note Webflow-specific performance context**:
   - Webflow sites load jQuery by default — avoid loading it again
   - Webflow's CSS is generated — avoid overriding with `!important` unless necessary
   - Webflow loads Lottie, GSAP, Swiper conditionally — check before adding duplicates

### Phase 4: Correctness & Compatibility Review

8. **Check code correctness**:
   - Syntax errors or typos
   - Missing semicolons or brackets
   - Undefined variables or functions
   - Incorrect CSS selectors that won't match Webflow's generated class names

9. **Check Webflow compatibility**:

   | Pattern | Issue | Fix |
   |---------|-------|-----|
   | `DOMContentLoaded` in Webflow | May fire before Webflow interactions | Use `Webflow.push()` |
   | jQuery `$()` before Webflow loads | Undefined `$` | Wrap in `Webflow.push()` or `$(document).ready()` |
   | Targeting auto-generated class names (e.g., `.w-nav`) | Breaks on redesign | Target custom classes instead |
   | Using `id` attributes on CMS items | IDs may not be unique | Use classes |
   | CSS `!important` overrides | Hard to debug | Use more specific selectors |
   | `document.querySelector` on CMS dynamic content | Element may not exist | Add null checks |

10. **Check browser compatibility** for the target audience:
    - ES6+ syntax without transpilation
    - CSS properties with limited support (e.g., `container-queries`, `has()`)
    - Web APIs unavailable in older browsers

### Phase 5: Code Quality Review

11. **Review code quality**:
    - Is the code readable and maintainable?
    - Are there magic numbers or hardcoded values that should be variables?
    - Is there dead code (unreachable statements, unused variables)?
    - Are event listeners removed when no longer needed?
    - Does CSS follow a consistent naming convention?

12. **Check for Webflow Designer conflicts**:
    - CSS that overrides Webflow's responsive breakpoints
    - Scripts that interfere with Webflow's interactions/animations
    - Embed code that conflicts with Webflow's scroll behavior

### Phase 6: Report & Recommendations

13. **Generate a structured report**:

```
## Code Review Report

**Files/Blocks Reviewed:** [list]
**Review Date:** [date]

### Critical Issues (must fix before publishing)
- [Issue]: [Description] → [Fix]

### Warnings (should fix)
- [Issue]: [Description] → [Recommendation]

### Suggestions (nice to have)
- [Issue]: [Description] → [Recommendation]

### Passed Checks
- [List what looks good]

### Summary
[Overall assessment and priority order for fixes]
```

14. **Offer next steps**:
    - Fix issues inline (with corrected code snippets)
    - Re-review after fixes
    - Proceed to safe-publish if no critical issues remain

## Examples

**User prompt:**
```
Review this code I'm adding to my site's <head>:

<script src="http://cdn.example.com/analytics.js"></script>
<script>
  var API_KEY = "sk-abc123";
  $(document).ready(function() {
    document.querySelector('.cta-button').addEventListener('click', function() {
      eval(userInput);
    });
  });
</script>
```

**Code Review Report:**

### Critical Issues

1. **Exposed API Key** — `var API_KEY = "sk-abc123"` is visible to anyone who views source.
   - Fix: Move to a server-side proxy or environment variable. Never store secrets in client-side code.

2. **Unsafe `eval()`** — `eval(userInput)` executes arbitrary code from user input.
   - Fix: Remove `eval()`. Determine what `userInput` represents and use a safe alternative.

### Warnings

3. **Mixed Content** — Script loaded over `http://` will be blocked on `https://` Webflow sites.
   - Fix: Change to `https://cdn.example.com/analytics.js`.

4. **Potential Null Reference** — `document.querySelector('.cta-button')` returns `null` if the element doesn't exist.
   - Fix: Add a null check: `var btn = document.querySelector('.cta-button'); if (btn) { btn.addEventListener(...); }`

### Suggestions

5. **jQuery Redundancy** — Webflow already loads jQuery. `$(document).ready()` works, but ensure you're not also loading jQuery separately.

### Passed Checks
- No render-blocking issues (single script tag)
- No duplicate library loading detected

### Summary
**Do not publish until Critical Issues are resolved.** The exposed API key and `eval()` call are security vulnerabilities. Fix these first, then address the mixed content warning.

---

**User prompt:**
```
Can you review this CSS I added to fix the navbar?

.navbar { position: fixed !important; z-index: 9999 !important; }
.w-nav { background: transparent !important; }
```

**Code Review Report:**

### Warnings

1. **Targeting Webflow internal class `.w-nav`** — This class is generated by Webflow and may change. It also overrides Webflow's own navbar styles globally.
   - Fix: Add a custom class to your Navbar in the Designer and target that instead: `.my-navbar { background: transparent; }`

2. **Excessive `!important` usage** — Both rules use `!important`, making future overrides difficult and signaling a specificity conflict.
   - Fix: Increase selector specificity instead: `.navbar-wrapper .navbar { position: fixed; z-index: 9999; }`

### Passed Checks
- No security issues
- No performance issues
- `z-index: 9999` is reasonable for a fixed navbar

### Summary
Low-risk CSS, but the `.w-nav` selector is fragile. Refactor to use custom classes for long-term maintainability.

## Guidelines

### Security First

- Always check for exposed secrets before anything else — these are deploy blockers
- Flag any use of `eval()`, `Function()`, or `innerHTML` with untrusted data as Critical
- Treat third-party script URLs as potential supply chain risks — recommend verifying vendor

### Webflow-Specific Rules

- **Never target `.w-*` classes** in overrides — these are Webflow internals
- **Wrap DOM-ready code in `Webflow.push()`** for compatibility with Webflow's loader:
  ```js
  Webflow.push(function() {
    // safe to use $ and query DOM here
  });
  ```
- **Avoid duplicating libraries Webflow already loads**: jQuery, Lottie, Swiper, GSAP (on Webflow sites using interactions)
- **Use `defer` on all non-critical scripts** in `<head>` to avoid render-blocking

### Severity Levels

- **Critical**: Must fix before publishing (security vulnerabilities, breaking errors)
- **Warning**: Should fix soon (performance, fragile selectors, compatibility gaps)
- **Suggestion**: Nice to have (code quality, maintainability)

### Report Format

- Lead with Critical issues — never bury them
- Provide a specific fix for every issue, not just a description
- Include corrected code snippets when possible
- End with a clear go/no-go recommendation for publishing

### Scope Limits

- Do not refactor working code beyond what is needed to fix issues
- Do not opine on design choices (colors, fonts, layout) — focus on code
- Do not audit Webflow Designer settings (use site-audit for that)
