# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build & Development

No build step required. Open `index.html` directly in a browser:
```bash
open index.html
```

Or run a local server:
```bash
python3 -m http.server 8000
```

### Running Tests

```bash
python3 -m unittest tests.test_website -v
```

Tests verify: HTML file existence/validity, navigation links, CSS linking, required sections.

## Architecture

Personal portfolio website for Zejiang Guo with 4 pages:
- `index.html` - Introduction, summary, skills grid, contact
- `experience.html` - Work history timeline
- `education.html` - Education and certifications
- `others.html` - Links and profiles

Shared styling in `styles.css` with CSS custom properties for theming.

## CSS Components

Key classes defined in `styles.css`:
- `.header-section` - Page header with gradient background
- `.card` - Content cards with colored left border
- `.skills-grid` / `.skill-tag` - Skills display grid
- `.timeline-item` / `.date` - Work experience timeline
- `.contact-grid` / `.contact-item` - Contact info layout
- `.contact-info` - Flexible link layout (others page)

Color scheme uses CSS variables (`:root`) - modify `--primary`, `--secondary`, `--tertiary`, `--accent` for theming.

## Development Workflow

1. For new pages: Copy existing HTML structure, update nav active state
2. For styling changes: Edit `styles.css`, use existing CSS variables
3. After changes: Run tests to verify structure integrity
4. Use `Task` tool with parallel agents for multi-page updates

## Deployment

Site is hosted on GitHub Pages at: **https://iamwhatever.github.io/**

To deploy changes:
```bash
git add .
git commit -m "Description of changes"
git push
```

Changes auto-deploy in 1-2 minutes. Check status at:
https://github.com/iamwhatever/iamwhatever.github.io/actions

## Repository Notes

- **Repository is PUBLIC** - Do not include sensitive personal information
- Website hosted via GitHub Pages at https://iamwhatever.github.io/

### Privacy Guidelines

**IMPORTANT: Before committing, verify no sensitive information is included:**
- No phone numbers
- No email addresses
- No home addresses or specific locations
- No resume/CV PDF files
- No SSN, financial info, or other PII

**Allowed personal info:**
- LinkedIn profile: https://www.linkedin.com/in/zejiang-guo-56b9a855/
- Professional photos (no location metadata)
- Public project descriptions
- Work history (company names, titles, dates)
- Education history
- Skills and certifications

### Planned Additions
- Personal photo
- Project information/portfolio

## Allowed Commands

Claude Code can run git commands directly in this project:
- `git status`, `git add`, `git commit`, `git push`
- `git diff`, `git log`
