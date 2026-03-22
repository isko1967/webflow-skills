## Project Overview

Webflow Skills is a marketplace-ready collection of agent skills for Claude Code, Cursor, and compatible agents. Skills extend agents with specialized Webflow capabilities: CMS management, site auditing, safe publishing, code components, and CLI integration. **This is a pure documentation project** — no compiled code, just SKILL.md files that guide agent behavior.

## Repository Structure

```
webflow-skills/
├── plugins/
│   ├── webflow-skills/              # CMS, audit, publish skills (10 skills)
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/
│   │       ├── accessibility-audit/SKILL.md
│   │       ├── asset-audit/SKILL.md
│   │       ├── bulk-cms-update/SKILL.md
│   │       ├── cms-best-practices/SKILL.md
│   │       ├── cms-collection-setup/SKILL.md
│   │       ├── custom-code-management/SKILL.md
│   │       ├── flowkit-naming/SKILL.md
│   │       ├── link-checker/SKILL.md
│   │       ├── safe-publish/SKILL.md
│   │       └── site-audit/SKILL.md
│   ├── webflow-code-component-skills/ # React component skills (7 skills)
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/
│   │       ├── component-audit/SKILL.md
│   │       ├── component-scaffold/SKILL.md
│   │       ├── convert-component/SKILL.md  (+ references/prop-types.md)
│   │       ├── deploy-guide/SKILL.md
│   │       ├── local-dev-setup/SKILL.md    (+ references/EXAMPLES.md)
│   │       ├── pre-deploy-check/SKILL.md
│   │       └── troubleshoot-deploy/SKILL.md (+ references/ERROR_CATALOG.md)
│   └── webflow-cli-skills/          # CLI wrapper skills (5 skills)
│       ├── .claude-plugin/plugin.json
│       └── skills/
│           ├── code-component-command/SKILL.md
│           ├── designer-extension-command/SKILL.md
│           ├── devlink-command/SKILL.md
│           ├── webflow-cli-troubleshooter/SKILL.md
│           └── webflow-cloud-command/SKILL.md
├── agents/
│   └── webflow-agent.md             # Agent setup + MCP tools reference
├── assets/logo.svg
├── .claude-plugin/marketplace.json  # Claude Code marketplace entry (all 3 plugins)
├── .cursor-plugin/
│   ├── plugin.json                  # Cursor plugin config (all 3 skill dirs + agents)
│   └── marketplace.json             # Cursor marketplace entry
├── .mcp.json                        # MCP server config
├── .github/workflows/ci.yml         # CI validation
├── AGENTS.md -> CLAUDE.md           # Symlink (required by CI)
├── CLAUDE.md                        # This file
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Key Config Files

- **`.mcp.json`** — Configures the Webflow MCP server at `https://mcp.webflow.com/mcp` (HTTP transport)
- **`.claude-plugin/marketplace.json`** — Lists all 3 plugins for the Claude Code marketplace
- **`.cursor-plugin/plugin.json`** — Cursor plugin pointing at all 3 skill dirs and the `agents/` dir
- **`agents/webflow-agent.md`** — Full agent setup guide including MCP tool reference, safety rules, response formats, and skill invocation patterns. This is the primary runtime reference for agents using these skills.
- **`AGENTS.md`** — Symlink to `CLAUDE.md` (required by CI; both files must exist)

## CI Validation

CI runs on push/PR to `main` (`.github/workflows/ci.yml`):

```bash
# Job 1: lint — checks structure
# 1. Required root files: README.md, LICENSE, CLAUDE.md, and AGENTS.md (must be a symlink)
# 2. .claude-plugin/marketplace.json exists
# 3. plugins/webflow-skills/.claude-plugin/plugin.json exists
# 4. Every dir under plugins/webflow-skills/skills/ has SKILL.md with name: and description: frontmatter

# Job 2: count-skills — writes skill count to GitHub Actions summary (informational only)
```

**Important:** CI only validates `plugins/webflow-skills/skills/`. The `webflow-code-component-skills` and `webflow-cli-skills` directories are NOT structurally validated by CI, but must still follow the same conventions.

There is no build step, test suite, or linter config — validation is purely structural.

## Skill Anatomy

Each skill is a single `SKILL.md` file in its own directory:

```
plugins/<plugin-name>/skills/<skill-name>/SKILL.md
```

Some skills include a `references/` subdirectory for supplementary documentation (e.g., error catalogs, prop type references, examples). These are not validated by CI but follow the same naming conventions.

### Required YAML Frontmatter

```yaml
---
name: skill-name       # 1-64 chars, lowercase alphanumeric + hyphens only
description: ...       # Up to 1024 chars; include trigger keywords agents will match on
---
```

### Optional Frontmatter Fields

```yaml
license: MIT
model: sonnet          # Override default model
allowed-tools: Read Grep Glob
```

### Required Content Sections

Every `SKILL.md` must have:

1. **Instructions** — Step-by-step guidance for the agent
2. **Examples** — Concrete prompts and expected agent responses
3. **Guidelines** — Specific rules, edge cases, error handling

Keep `SKILL.md` under 500 lines.

## Design Conventions

### Phased Workflows

All mutating skills follow this pattern:

> **Discovery → Analysis → Validation → Preview → Confirmation → Execution → Reporting**

### Safety-First Confirmations

- All write operations require an explicit user confirmation word — never just "yes" or "y"
- **safe-publish**: requires typing `"publish"`
- **Other write operations**: requires typing `"confirm"`
- Generic confirmations (`"yes"`, `"ok"`, `"go"`) must NOT trigger execution

### Batch Processing

Large datasets are split into batches with progress reporting:
- CMS items: 50 per batch
- Pages: 10-20 per batch
- Links: 100 per batch

### MCP-Routed Operations

All Webflow operations go through MCP tools — never direct API calls. Always call `webflow_guide_tool` first before any other Webflow MCP tool.

### Context Parameter

Every Webflow MCP tool call requires a `context` parameter:
- **Length**: 15-25 words (count carefully)
- **Perspective**: Third-person (not "I", "we", or "you")
- **Example**: `"Retrieving all CMS collections from the site to analyze content structure and identify optimization opportunities."`

### Response Format Standards

**Read operations (audits, analysis):**
```
📊 [Report Title]: [Site Name]

## Summary
[Key metrics]

## [Category]
[Findings]

💡 Recommendations:
1. [Action]
```

**Write operations (updates, creates):**
```
📋 Preview: [Operation Name]

## Changes to Apply (X items)
[1] ✓ Item Name
    Current: [value]
    New: [value]

⚠️ Type "[confirm]" to proceed.
```

### Icon Conventions

Use these consistently: 🔍 Discovery · 📋 Preview · 🔄 Processing · ✅ Success · ❌ Error · ⚠️ Warning · 💡 Tip · 📊 Report · 🎉 Complete · 🔴 Critical · 🟡 Medium · 🟢 Low

## MCP Tools Quick Reference

See `agents/webflow-agent.md` for the full reference. Key tools:

| Tool | Purpose |
|------|---------|
| `webflow_guide_tool` | **Always call first** — get best practices |
| `data_sites_tool` | Site operations: `list_sites`, `get_site`, `publish_site` |
| `data_cms_tool` | CMS: collections, fields, items (CRUD + publish) |
| `data_pages_tool` | Pages: list, metadata, content, settings |
| `data_components_tool` | Components: list, get/update content and properties |
| `data_scripts_tool` | Custom code and inline scripts |
| `element_tool` | Designer: get/select/update elements (requires Designer) |
| `style_tool` | Designer: create/update styles (requires Designer) |
| `ask_webflow_ai` | Ask questions about Webflow API |

Designer-dependent tools (`element_tool`, `element_builder`, `style_tool`, `variable_tool`, `de_*`) require Webflow Designer to be open and connected.

## Adding/Editing Skills

Follow `CONTRIBUTING.md`. Key steps:

1. Create `plugins/<plugin-family>/skills/<skill-name>/SKILL.md`
2. Add required frontmatter (`name:`, `description:`)
3. Write `Instructions`, `Examples`, and `Guidelines` sections
4. For supplementary docs, add a `references/` subdirectory
5. PR title format: `feat(skills): Add [skill-name]`
6. Test with Claude before submitting

When adding to `webflow-skills`, CI will automatically validate the new skill's structure.

## Important Constraints

- **No code to compile** — changes are always markdown edits
- **AGENTS.md must remain a symlink to CLAUDE.md** — do not replace it with a regular file
- **Never use direct Webflow API calls** — always route through MCP tools
- **plugin.json version** — `webflow-skills` is at `1.0.2`; update on breaking changes
