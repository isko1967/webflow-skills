---
name: multi-site-manager
description: Manage and synchronize content, settings, and structure across multiple Webflow sites simultaneously. Use for bulk site operations, cross-site content sync, site cloning, and multi-site audits.
---

# Multi-Site Manager

Coordinate operations across multiple Webflow sites with batch management, content synchronization, and cross-site auditing.

## Important Note

**ALWAYS use Webflow MCP tools for all operations:**
- Use Webflow MCP's `data_sites_tool` with action `list_sites` to enumerate all accessible sites
- Use Webflow MCP's `data_sites_tool` with action `get_site` for per-site details
- Use Webflow MCP's `data_cms_tool` for CMS operations across sites
- Use Webflow MCP's `webflow_guide_tool` to get best practices before starting
- DO NOT use any other tools or methods for Webflow operations
- All tool calls must include the required `context` parameter (15-25 words, third-person perspective)

## Instructions

### Phase 1: Discovery
1. **List all sites**: Use `data_sites_tool` with `list_sites` to fetch every accessible site
2. **Present site list**: Show site names, IDs, last published dates, and custom domains
3. **Ask user intent**: Determine the operation scope:
   - Select all sites
   - Select sites by name/ID
   - Filter by domain pattern or last-updated range

### Phase 2: Operation Selection
4. **Choose operation type**:
   - **Audit**: Run site-audit across selected sites, compare results
   - **CMS Sync**: Copy or mirror collection schemas between sites
   - **Bulk Publish**: Stage and publish multiple sites in sequence
   - **Settings Review**: Compare timezone, locale, and domain configs

### Phase 3: Execution
5. **Confirm scope**: Show selected sites and intended operation; require user to type `confirm` before proceeding
6. **Process in batches**: Handle up to 10 sites per batch; report progress after each batch
7. **Collect results**: Aggregate per-site outcomes into a unified report

### Phase 4: Reporting
8. **Cross-site summary**: Highlight differences and inconsistencies between sites
9. **Per-site breakdown**: Provide individual status for each site
10. **Recommendations**: Suggest standardization improvements where sites diverge

## Examples

**User prompt:**
```
Audit all my Webflow sites and compare their structure.
```

**Response:**
```
🌐 Multi-Site Audit

Found 4 sites:
1. Marketing Site (site-id-1) — last published Jan 15, 2026
2. Blog (site-id-2) — last published Jan 10, 2026
3. Docs (site-id-3) — last published Dec 20, 2025
4. E-commerce (site-id-4) — last published Jan 18, 2026

Running audit on all 4 sites... (1/4) Marketing Site ✅ (2/4) Blog ✅ ...

Cross-Site Comparison:
| Site       | Pages | Collections | Health |
|------------|-------|-------------|--------|
| Marketing  | 12    | 3           | 90/100 |
| Blog       | 8     | 2           | 85/100 |
| Docs       | 45    | 1           | 78/100 |
| E-commerce | 20    | 8           | 92/100 |

⚠️ Docs site has not been published in 33 days.
💡 Blog and Marketing share similar collection schemas — consider CMS sync.
```

## Guidelines

- **Safety first**: Always confirm before any mutating cross-site operation
- **Batch limit**: Process max 10 sites per batch to avoid rate limits
- **Read-only default**: Audit and compare operations require no confirmation
- **Progress reporting**: Show `(N/total)` progress for multi-site loops
- **Diff highlights**: Emphasize differences between sites, not just similarities
