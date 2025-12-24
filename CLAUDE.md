# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a web analysis toolkit project focused on auditing and optimizing websites, with special emphasis on Argentine legal compliance and SEO/performance analysis. The project contains Claude Code skills for automated web analysis and generated reports from analyzing specific websites.

## Repository Structure

### `.claude/skills/` - Claude Code Skills
Contains 11 specialized web analysis skills that are automatically invoked by Claude based on user requests:

**Legal & Compliance:**
- `legal-compliance-checker-ar/` - Argentine legal compliance (Ley 25.326, 24.240, 26.951)

**SEO & Content:**
- `seo-analyzer/` - Meta tags, titles, headers, keywords analysis
- `structured-data-validator/` - Schema.org, JSON-LD, microdata validation
- `meta-tags-checker/` - Open Graph, Twitter Cards, robots meta
- `canonical-checker/` - URL canonicalization and duplicate content
- `content-analyzer/` - Content quality, readability, keyword density

**Performance:**
- `page-speed-analyzer/` - Load times, Core Web Vitals indicators
- `resource-analyzer/` - Deep analysis of CSS, JS, images, fonts
- `lighthouse-runner/` - Google Lighthouse integration (requires CLI)

**Accessibility & Images:**
- `accessibility-checker/` - WCAG 2.1 compliance validation
- `image-analyzer/` - Alt text, lazy loading, formats, responsive images

### Root Directory Files
- `skills.md` - Original skill specifications and requirements
- `reporte-*.md` - Generated analysis reports for trasladosiguazutours.com website

## Skill Architecture

Each skill follows a consistent structure:

**YAML Frontmatter:**
```yaml
---
name: skill-name
description: What it does + When to use it (for Claude's decision-making)
allowed-tools: [WebFetch, Grep, Read, Bash]
---
```

**Content Sections:**
1. Purpose and overview
2. Detailed step-by-step instructions for analysis
3. Output format template (Markdown with tables)
4. Usage examples
5. Considerations, limitations, and best practices

## How Skills Work

Skills are **model-invoked** - Claude automatically selects and uses them based on:
- The `description` field in YAML frontmatter (critical for activation)
- Context of user's request
- Type of analysis needed

Skills cannot be called directly by users; they're activated when Claude recognizes a matching use case.

## Output Conventions

All skills generate reports in Markdown format with:
- **Score systems** (X/100) with ✅ ⚠️ ❌ indicators
- **Tables** for structured data presentation
- **Prioritized recommendations** (🔴 Critical, 🟡 Important, 🟢 Optimizations)
- **Checklists** for actionable items
- **Code examples** in fenced blocks with syntax highlighting

## Argentine Legal Compliance Focus

The `legal-compliance-checker-ar` skill is tailored for Argentina's specific regulations:
- **Ley 25.326** - Personal Data Protection
- **Ley 24.240** - Consumer Defense
- **Ley 26.951** - E-commerce

Key verification points:
- Privacy Policy with ARCO rights
- Terms & Conditions with 10-day refund policy
- CUIT, physical address, and company registration data

## Tool Restrictions

Skills use `allowed-tools` to enforce least-privilege access:
- **WebFetch** - Fetch and analyze web pages
- **Grep** - Search within HTML content
- **Read** - Read local files
- **Bash** - Execute commands (only for lighthouse-runner)

This prevents skills from making unintended system modifications.

## Testing Skills

To test a skill's functionality, ask Claude to analyze a website:

```
"Analiza https://example.com para cumplimiento legal argentino"
"Verifica el SEO de https://example.com"
"¿Qué tan accesible es https://example.com?"
```

Claude will automatically invoke the appropriate skill(s).

## Lighthouse Integration

The `lighthouse-runner` skill requires external setup:

**Prerequisites:**
```bash
npm install -g lighthouse
lighthouse --version
```

**Execution:**
- Runs Google Lighthouse CLI
- Generates JSON report
- Parses scores, Core Web Vitals, opportunities
- Creates comprehensive Markdown report

**Note:** This is the only skill requiring external dependencies.

## Report Generation Workflow

Based on existing reports in root directory, typical workflow:
1. User requests website analysis
2. Claude invokes relevant skill(s)
3. Skill fetches and analyzes website
4. Generates detailed Markdown report with:
   - Executive summary with scores
   - Detailed findings by category
   - Prioritized recommendations
   - Actionable checklists

## Combining Skills

Skills are designed to complement each other:
- SEO analysis: `seo-analyzer` + `structured-data-validator` + `meta-tags-checker`
- Performance audit: `page-speed-analyzer` + `resource-analyzer` + `lighthouse-runner`
- Full accessibility review: `accessibility-checker` + `image-analyzer`
- E-commerce review: `legal-compliance-checker-ar` + SEO + Performance skills

## Skill Modification Guidelines

When updating skills:

1. **description field is critical** - This determines when Claude activates the skill
2. **Maintain output format consistency** - All reports use similar structure
3. **Update allowed-tools only if necessary** - Security boundary
4. **Test description changes** - Verify skill is still activated correctly
5. **Keep instructions step-by-step** - Claude follows them sequentially

## Language Context

- **Skill content**: Spanish (Argentina) - aligns with target market
- **Technical terms**: Often kept in English (SEO, Core Web Vitals, etc.)
- **Reports**: Spanish with technical English terms where standard
- **Code examples**: Universal web standards (HTML, CSS, JSON)
