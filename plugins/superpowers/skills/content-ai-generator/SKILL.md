---
name: content-ai-generator
description: Generate, rewrite, and bulk-populate Webflow CMS content using AI. Use for creating blog posts, product descriptions, SEO metadata, or populating new collections with draft content at scale.
---

# Content AI Generator

AI-powered content generation for Webflow CMS collections — scaffold drafts, rewrite existing items, and bulk-populate fields with structured content.

## Important Note

**ALWAYS use Webflow MCP tools for all operations:**
- Use Webflow MCP's `data_sites_tool` with action `list_sites` / `get_site` for site selection
- Use Webflow MCP's `data_cms_tool` with action `get_collection_list` and `get_collection_details` for schema inspection
- Use Webflow MCP's `data_cms_tool` with action `create_collection_item` / `update_collection_item` for writing content
- Use Webflow MCP's `webflow_guide_tool` to get best practices before starting
- DO NOT use any other tools or methods for Webflow operations
- All tool calls must include the required `context` parameter (15-25 words, third-person perspective)

## Instructions

### Phase 1: Collection & Schema Discovery
1. **Select site**: Ask user for site ID or list available sites
2. **Select collection**: List all CMS collections; ask user which one to populate
3. **Inspect schema**: Fetch full field schema with `get_collection_details` to understand all fields, types, and constraints

### Phase 2: Content Strategy
4. **Ask generation mode**:
   - **Seed from outline**: User provides a topic list; generate one item per topic
   - **Bulk fill**: Generate N new draft items based on collection schema
   - **Rewrite existing**: Improve or rewrite content in existing draft items
   - **SEO metadata**: Generate/optimize name, slug, meta-description fields only
5. **Set tone & style**: Ask for brand voice (professional, casual, technical, playful)
6. **Preview sample**: Generate one sample item and show it for approval before bulk generation

### Phase 3: Confirmation
7. **Show generation plan**: Display count of items to create/update, fields to populate
8. **Require confirmation**: User must type `generate` to proceed with bulk creation
9. **Warn about limits**: Note that all items will be created as drafts (never published directly)

### Phase 4: Execution
10. **Generate in batches**: Create/update 50 items per batch with progress reporting
11. **Log skipped items**: Report any items that failed validation or were skipped
12. **All items as drafts**: Never set `isArchived: false` or `isDraft: false` without explicit user instruction

### Phase 5: Review & Export
13. **Summary report**: Show total created, updated, skipped counts
14. **Next steps**: Remind user to review drafts in Webflow before publishing
15. **Optional export**: Offer to export generated content as JSON or CSV for review

## Examples

**User prompt:**
```
Generate 10 blog post drafts about Webflow features for my Blog collection.
```

**Response:**
```
📝 Content AI Generator

Site: My Company Website
Collection: Blog Posts (9 existing items)

Schema detected:
- Name (PlainText, required)
- Slug (PlainText, required)
- Post Body (RichText)
- Post Summary (PlainText, max 300 chars)
- Main Image (Image) — will be left empty
- Featured (Switch) — default: false

Generation plan:
- 10 new draft items
- Topics: Webflow features (AI will generate varied topics)
- Tone: Professional

Sample item preview:
---
Name: "Webflow Interactions 2.0: Building Animations Without Code"
Slug: webflow-interactions-2
Post Summary: "Discover how Webflow Interactions 2.0 lets designers create complex, scroll-triggered animations directly in the visual editor — no JavaScript required."
Post Body: [400-word article draft]
---

Type `generate` to create all 10 drafts, or adjust the plan above.
```

## Guidelines

- **Draft only**: All generated items must have `isDraft: true`; never auto-publish AI content
- **Schema-aware**: Respect field type constraints (max length, required fields, option sets)
- **Preview first**: Always show one sample before bulk generation
- **Idempotent slugs**: Generate unique slugs; check for collisions before writing
- **Image fields**: Leave image/file fields empty unless user provides media URLs
- **Transparent output**: Show exactly which fields were populated vs skipped
