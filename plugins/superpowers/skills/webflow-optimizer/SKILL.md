---
name: webflow-optimizer
description: Analyze and optimize Webflow site performance, SEO scores, and content quality across pages and CMS collections. Use for performance audits, SEO gap analysis, content scoring, and generating optimization action plans.
---

# Webflow Optimizer

Deep performance, SEO, and content quality analysis for Webflow sites — with prioritized, actionable optimization recommendations.

## Important Note

**ALWAYS use Webflow MCP tools for all operations:**
- Use Webflow MCP's `data_sites_tool` for site metadata and domain info
- Use Webflow MCP's `data_pages_tool` with action `list_pages` for page-level SEO analysis
- Use Webflow MCP's `data_cms_tool` for collection and item content analysis
- Use Webflow MCP's `webflow_guide_tool` to get best practices before starting
- DO NOT use any other tools or methods for Webflow operations
- All tool calls must include the required `context` parameter (15-25 words, third-person perspective)

## Instructions

### Phase 1: Site & Scope Selection
1. **Select site**: Ask for site ID or list available sites
2. **Choose optimization focus**:
   - **SEO**: Meta titles, descriptions, OG tags, heading structure, slug quality
   - **Performance**: Image count per page, custom code bloat, embed count
   - **Content quality**: Reading level, field completeness, content length
   - **Full audit**: All three dimensions combined
3. **Set priority threshold**: Ask user if they want all issues or only High/Critical

### Phase 2: Data Collection
4. **Fetch pages**: Use `data_pages_tool` with `list_pages` for full page inventory
5. **Fetch collections**: Use `data_cms_tool` with `get_collection_list` then `get_collection_details` for schema details
6. **Fetch items**: Sample up to 20 items per collection for content analysis

### Phase 3: Analysis
7. **SEO scoring per page** (0–100):
   - Title: present (15 pts), length 50-60 chars (10 pts)
   - Meta description: present (15 pts), length 120-160 chars (10 pts)
   - OG tags: present (10 pts)
   - Slug: lowercase, no stop words, under 60 chars (10 pts)
   - Heading structure: H1 present on template pages (10 pts)
   - Canonical set for CMS template pages (10 pts)
8. **Content completeness per collection** (0–100):
   - Required fields filled (40 pts)
   - Optional fields filled (30 pts)
   - Item count > 0 (30 pts)
9. **Identify critical issues**: Missing required fields, duplicate slugs, empty collections

### Phase 4: Prioritized Recommendations
10. **Rank issues by impact**:
    - 🔴 Critical (score impact > 20 pts): Fix immediately
    - ⚠️ High (score impact 10–20 pts): Fix this sprint
    - 💡 Medium (score impact < 10 pts): Backlog
11. **Generate action plan**: Ordered list of specific fixes with expected score improvement
12. **Show before/after projection**: Estimated score after all fixes applied

### Phase 5: Export
13. **Offer export formats**: Markdown action plan, JSON data, CSV issue list
14. **Include quick wins**: Highlight top 5 fixes that give the most score improvement

## Examples

**User prompt:**
```
Run a full SEO optimization audit on my site.
```

**Response:**
```
🚀 Webflow Optimizer — SEO Audit

Site: My Company Website
Pages analyzed: 12 (8 static, 4 CMS templates)
Collections analyzed: 3

Overall SEO Score: 67/100

🔴 Critical Issues (3):
1. Home page missing meta description (–15 pts)
2. Blog Posts collection: 4/9 items missing post summary (used as meta desc) (–12 pts)
3. Duplicate slug detected: /services and /our-services both exist (–10 pts)

⚠️ High Priority (4):
4. About page title is 78 chars (over 60-char limit) (–8 pts)
5. OG image not set on 6 pages (–6 pts)
6. Blog template page missing canonical URL setting (–6 pts)
7. 3 slugs contain stop words (–4 pts)

💡 Medium Priority (2):
8. Careers page meta description is 95 chars (under 120-char minimum) (–3 pts)
9. Portfolio collection has 0 items (empty collection) (–2 pts)

🎯 Top 5 Quick Wins (estimated +38 pts):
1. Add meta description to Home → +15 pts
2. Fill Post Summary for 4 blog items → +12 pts
3. Resolve duplicate slug → +10 pts
4. Shorten About page title → +8 pts
5. Add OG images to 6 pages → +6 pts

Projected score after fixes: 92/100

Export this report? (markdown/json/csv/no)
```

## Guidelines

- **Read-only**: This skill only reads data; no mutations are made
- **Score transparency**: Show point breakdown so users understand scoring
- **Actionable specificity**: Name the exact page/collection/field for every issue
- **Batch page analysis**: For sites with 50+ pages, process in batches of 25
- **No guessing**: Only flag issues detectable from available MCP data; do not infer missing info
- **Slug analysis**: Check for stop words (a, an, the, of, in, etc.) and over-length slugs (>60 chars)
