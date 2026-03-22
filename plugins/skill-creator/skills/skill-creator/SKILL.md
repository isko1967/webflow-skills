---
name: skill-creator
description: Scaffold a new Webflow skill with correct SKILL.md frontmatter, directory structure, and conventions. Use when creating a new skill, adding a skill to a plugin, or generating a skill template for webflow-skills, webflow-code-component-skills, or webflow-cli-skills.
---

# Skill Creator

Interactively scaffold a new Webflow skill `SKILL.md` with valid frontmatter, required sections, and adherence to repository conventions.

## Instructions

### Phase 1: Gather Requirements

1. **Identify target plugin**: Ask which plugin family the new skill belongs to:
   - `webflow-skills` — CMS, audit, publish, asset, naming operations
   - `webflow-code-component-skills` — React code component workflows
   - `webflow-cli-skills` — CLI command wrappers
2. **Get skill name**: Ask for the skill name. Enforce constraints:
   - 1–64 characters
   - Lowercase alphanumeric and hyphens only (e.g. `bulk-cms-update`)
   - Must not duplicate an existing skill name in the target plugin
3. **Get skill description**: Ask for a one-sentence description (up to 1024 chars). Remind the user to include trigger keywords so agents know when to invoke the skill.
4. **Determine mutating vs. read-only**: Ask whether the skill modifies Webflow data (mutating) or only reads it (read-only). Mutating skills require explicit user confirmation steps.

### Phase 2: Scaffold Directory & File

5. **Create directory**:
   ```
   plugins/<plugin-name>/skills/<skill-name>/
   ```
6. **Write `SKILL.md`** with the template below, substituting collected values.

### Phase 3: Validate Structure

7. **Check frontmatter**: Confirm `name:` and `description:` fields are present and within length limits.
8. **Check sections**: Confirm `## Instructions`, `## Examples`, and `## Guidelines` sections exist.
9. **Check line count**: Warn if the file exceeds 500 lines.
10. **Check naming**: Confirm the directory name matches the `name:` frontmatter value exactly.

### Phase 4: Report & Next Steps

11. **Show created path** and a summary of the skill.
12. **Suggest next steps**:
    - Register the plugin in `.claude-plugin/marketplace.json` if adding to a new plugin.
    - Run CI checks locally (see `CONTRIBUTING.md`).
    - Open a PR with title format: `feat(skills): Add <skill-name>`.

## SKILL.md Template

Use this template when writing the new skill file:

```markdown
---
name: <skill-name>
description: <one-sentence description with trigger keywords>
---

# <Skill Display Name>

<One paragraph overview of what this skill does and when to use it.>

## Important Note

**ALWAYS use Webflow MCP tools for all Webflow operations.**
- Use `data_sites_tool`, `data_cms_tool`, `data_pages_tool`, etc. via MCP — never direct API calls.
- All MCP tool calls must include the required `context` parameter (15–25 words, third-person perspective).
<!-- Remove this section if the skill does not call Webflow MCP. -->

## Instructions

### Phase 1: Discovery
1. <First step>
2. <Second step>

### Phase 2: Analysis
3. <Third step>

<!-- Add phases as needed. Mutating skills MUST include an explicit confirmation phase. -->

### Confirmation Phase (mutating skills only)
- Display a clear summary of all changes about to be made.
- Require the user to type **"confirm"** (not just "yes") before proceeding.
- Abort cleanly if the user does not confirm.

### Execution Phase
- Process items in batches of 50.
- Report progress after each batch.
- Log errors without stopping the full run.

## Examples

**User prompt:**
\`\`\`
<example user request>
\`\`\`

**Agent response:**
\`\`\`
<example agent output>
\`\`\`

## Guidelines

### Safety
- <Describe any safety constraints, e.g. read-only vs. mutating behaviour.>
- Never skip the confirmation step for mutating operations.

### Error Handling
- Report partial failures without aborting the entire operation.
- Offer retry for transient MCP errors.

### Performance
- Paginate large result sets; show progress for 20+ items.
- Limit item samples to 3–5 per collection.
```

## Examples

**User prompt:**
```
Create a new skill called "collection-cleaner" in webflow-skills that deletes draft CMS items older than 90 days.
```

**Agent response:**
```
I'll scaffold a new skill for you. Here's what I'll create:

- Plugin:     webflow-skills
- Skill name: collection-cleaner
- Path:       plugins/webflow-skills/skills/collection-cleaner/SKILL.md
- Type:       Mutating (requires user confirmation before deleting items)

Shall I proceed? (yes/no)
```

*(After user confirms)*

```
✅ Created: plugins/webflow-skills/skills/collection-cleaner/SKILL.md

Frontmatter:
  name: collection-cleaner
  description: Delete draft CMS items older than 90 days ...

Sections: Instructions ✓  Examples ✓  Guidelines ✓
Line count: 142 (within 500-line limit) ✓

Next steps:
1. Review and expand the scaffolded SKILL.md.
2. CI will validate frontmatter on your next push to main.
3. PR title: feat(skills): Add collection-cleaner
```

**User prompt:**
```
Add a read-only skill "page-speed-audit" to webflow-skills.
```

**Agent response:**
```
I'll scaffold a read-only skill:

- Plugin:     webflow-skills
- Skill name: page-speed-audit
- Path:       plugins/webflow-skills/skills/page-speed-audit/SKILL.md
- Type:       Read-only (no confirmation step needed)

Creating now...

✅ Created: plugins/webflow-skills/skills/page-speed-audit/SKILL.md
```

## Guidelines

### Naming Rules
- Skill directory name **must exactly match** the `name:` frontmatter value.
- Use hyphens, not underscores or spaces.
- Names must be unique within the target plugin.

### Description Quality
- Include action verbs and domain keywords so agents recognise when to invoke the skill.
- Good: `"Audit Webflow pages for missing SEO metadata and generate a fix report."`
- Avoid vague descriptions: `"Does page stuff."`

### Safety Defaults
- Default to requiring explicit confirmation for any skill that creates, updates, or deletes Webflow content.
- Read-only skills (list, audit, report) do not need a confirmation step.

### Section Requirements
Every `SKILL.md` must contain:
- `## Instructions` — phased, numbered steps
- `## Examples` — at least one worked example with user prompt and agent response
- `## Guidelines` — constraints, error handling, and best practices

### Line Limit
Keep `SKILL.md` under 500 lines. If the skill is complex, split responsibilities into multiple focused skills.
