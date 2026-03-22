---
name: learning-output-style
description: Learn and adapt output formatting style based on user feedback and preferences. Remembers preferred report formats, verbosity levels, table vs list layouts, and export styles for Webflow operations. Trigger with phrases like "remember my output style", "learn my formatting preferences", "adapt output format", or "use my preferred style".
---

# Learning Output Style

Observes, records, and applies the user's preferred output formatting and reporting style across all Webflow skill operations.

## Instructions

### Phase 1: Style Discovery

1. **Prompt for preferences**: If no style profile exists, ask the user to describe their preferred output format:
   - Verbosity: brief (counts + summary only), standard (tables + descriptions), detailed (full data + examples)
   - Layout: tables, bullet lists, or prose paragraphs
   - Export format: markdown, JSON, CSV, or plain text
   - Tone: technical (field names, IDs) vs. plain language (friendly labels)
   - Section ordering: summary-first vs. detail-first

2. **Infer from feedback**: When the user says things like "shorter", "more detail", "use a table", "skip the headers", record these as style adjustments.

### Phase 2: Style Profile Management

3. **Store style profile**: Persist preferences in a `.claude-output-style.json` file in the project root with the following shape:

```json
{
  "verbosity": "standard",
  "layout": "tables",
  "exportFormat": "markdown",
  "tone": "technical",
  "sectionOrder": "summary-first",
  "overrides": {}
}
```

4. **Update on feedback**: When the user provides explicit style feedback during any skill session, update the profile immediately and confirm the change.

5. **Show current profile**: When asked ("what's my output style?", "show my preferences"), display the full profile in a readable format.

### Phase 3: Style Application

6. **Apply on load**: At the start of any Webflow skill operation, check for `.claude-output-style.json` and honor all settings when generating reports, summaries, and exports.

7. **Verbosity rules**:
   - `brief`: One-line summary per item, totals only, no field schemas
   - `standard`: Section headers, counts, key fields, one example per collection
   - `detailed`: Full schemas, all items listed, all metadata included

8. **Layout rules**:
   - `tables`: Use markdown tables for collections, pages, assets
   - `lists`: Use bullet/numbered lists throughout
   - `prose`: Narrative paragraphs with inline values

9. **Tone rules**:
   - `technical`: Show raw field slugs, collection IDs, timestamps
   - `plain`: Use display names, human-readable dates, friendly labels

### Phase 4: Confirmation & Reset

10. **Confirm changes**: After updating any preference, echo back the new value: `Output style updated: verbosity → brief`.

11. **Reset profile**: When user says "reset my output style" or "forget my preferences", delete the profile file and confirm.

## Examples

**Set initial preferences:**
> "Remember that I prefer brief output with tables and technical field names."
→ Creates `.claude-output-style.json` with `verbosity: brief`, `layout: tables`, `tone: technical`.

**Inline feedback:**
> *(After a verbose report)* "Too long — keep it shorter next time."
→ Updates `verbosity` to `brief` and confirms.

**Check current style:**
> "What output style are you using?"
→ Displays current profile in a table.

**Reset:**
> "Forget my output preferences."
→ Deletes `.claude-output-style.json` and confirms.

## Guidelines

- Never ask for style preferences more than once per session if a profile already exists.
- Apply style silently — do not announce "applying your style" before every operation.
- Style preferences affect formatting only, never the data returned or the operations performed.
- If a preference is ambiguous (e.g., "make it nicer"), ask a single clarifying question.
- Profile changes take effect immediately for the current session and all future sessions.
- Do not store sensitive data (API keys, tokens) in the style profile.
