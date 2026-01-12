#!/usr/bin/env python3
"""
Tests for the static HTML/CSS portfolio website.

How to run the tests:
    cd /Users/zejiangguo/workplace/test
    python3 -m pytest tests/test_website.py -v

Or without pytest (using unittest):
    cd /Users/zejiangguo/workplace/test
    python3 -m unittest tests.test_website -v

Or run directly:
    cd /Users/zejiangguo/workplace/test/tests
    python3 test_website.py

Requirements:
    - Python 3.6+
    - No external dependencies required (uses built-in libraries)
"""

import os
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path


# Base directory of the website (parent of tests folder)
# Use resolve() to get the real absolute path, handling symlinks and relative paths correctly
BASE_DIR = Path(__file__).resolve().parent.parent

# HTML files to test
HTML_FILES = ['index.html', 'experience.html', 'education.html', 'others.html']

# Expected navigation links (each page should have these)
EXPECTED_NAV_LINKS = {
    'index.html': 'Introduction',
    'experience.html': 'Experience',
    'education.html': 'Education',
    'others.html': 'Others'
}


class HTMLValidationParser(HTMLParser):
    """Parser to validate HTML structure and extract information."""

    def __init__(self):
        super().__init__()
        self.errors = []
        self.tag_stack = []
        self.nav_links = {}  # href -> text
        self.in_nav = False
        self.in_a_tag = False
        self.current_href = None
        self.has_doctype = False
        self.has_html = False
        self.has_head = False
        self.has_body = False
        self.has_nav = False
        self.has_main = False
        self.css_links = []
        self.card_count = 0
        self.current_tag_classes = []

        # Self-closing tags that don't need closing tags
        self.void_elements = {
            'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'
        }

    def handle_decl(self, decl):
        if decl.lower().startswith('doctype'):
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attrs_dict = dict(attrs)

        if tag not in self.void_elements:
            self.tag_stack.append(tag)

        if tag == 'html':
            self.has_html = True
        elif tag == 'head':
            self.has_head = True
        elif tag == 'body':
            self.has_body = True
        elif tag == 'nav':
            self.has_nav = True
            self.in_nav = True
        elif tag == 'main':
            self.has_main = True
        elif tag == 'link':
            rel = attrs_dict.get('rel', '')
            href = attrs_dict.get('href', '')
            if rel == 'stylesheet' and href:
                self.css_links.append(href)
        elif tag == 'a' and self.in_nav:
            self.in_a_tag = True
            self.current_href = attrs_dict.get('href', '')

        # Check for card class
        class_attr = attrs_dict.get('class', '')
        if 'card' in class_attr.split():
            self.card_count += 1

    def handle_endtag(self, tag):
        tag = tag.lower()

        if tag in self.void_elements:
            return

        if tag == 'nav':
            self.in_nav = False
        elif tag == 'a':
            self.in_a_tag = False
            self.current_href = None

        if self.tag_stack:
            if self.tag_stack[-1] == tag:
                self.tag_stack.pop()
            else:
                # Try to find matching tag
                for i in range(len(self.tag_stack) - 1, -1, -1):
                    if self.tag_stack[i] == tag:
                        self.errors.append(f"Mismatched tags: expected </{self.tag_stack[-1]}> but got </{tag}>")
                        self.tag_stack = self.tag_stack[:i]
                        break

    def handle_data(self, data):
        if self.in_a_tag and self.in_nav and self.current_href:
            text = data.strip()
            if text:
                self.nav_links[self.current_href] = text

    def get_validation_result(self):
        """Return validation result with any unclosed tags."""
        if self.tag_stack:
            self.errors.append(f"Unclosed tags: {', '.join(self.tag_stack)}")
        return {
            'valid': len(self.errors) == 0,
            'errors': self.errors,
            'has_doctype': self.has_doctype,
            'has_html': self.has_html,
            'has_head': self.has_head,
            'has_body': self.has_body,
            'has_nav': self.has_nav,
            'has_main': self.has_main,
            'css_links': self.css_links,
            'nav_links': self.nav_links,
            'card_count': self.card_count
        }


def parse_html_file(filepath):
    """Parse an HTML file and return validation results."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    parser = HTMLValidationParser()
    parser.feed(content)
    return parser.get_validation_result()


class TestHTMLFilesExist(unittest.TestCase):
    """Test that all required HTML files exist."""

    def test_index_html_exists(self):
        """Test that index.html exists."""
        filepath = BASE_DIR / 'index.html'
        self.assertTrue(filepath.exists(), f"index.html not found at {filepath}")

    def test_experience_html_exists(self):
        """Test that experience.html exists."""
        filepath = BASE_DIR / 'experience.html'
        self.assertTrue(filepath.exists(), f"experience.html not found at {filepath}")

    def test_education_html_exists(self):
        """Test that education.html exists."""
        filepath = BASE_DIR / 'education.html'
        self.assertTrue(filepath.exists(), f"education.html not found at {filepath}")

    def test_others_html_exists(self):
        """Test that others.html exists."""
        filepath = BASE_DIR / 'others.html'
        self.assertTrue(filepath.exists(), f"others.html not found at {filepath}")

    def test_styles_css_exists(self):
        """Test that styles.css exists."""
        filepath = BASE_DIR / 'styles.css'
        self.assertTrue(filepath.exists(), f"styles.css not found at {filepath}")


class TestHTMLValidity(unittest.TestCase):
    """Test that HTML files are valid."""

    def test_index_html_valid(self):
        """Test that index.html is valid HTML."""
        result = parse_html_file(BASE_DIR / 'index.html')
        self.assertTrue(result['has_doctype'], "index.html missing DOCTYPE declaration")
        self.assertTrue(result['has_html'], "index.html missing <html> tag")
        self.assertTrue(result['has_head'], "index.html missing <head> tag")
        self.assertTrue(result['has_body'], "index.html missing <body> tag")
        self.assertTrue(result['valid'], f"index.html has HTML errors: {result['errors']}")

    def test_experience_html_valid(self):
        """Test that experience.html is valid HTML."""
        result = parse_html_file(BASE_DIR / 'experience.html')
        self.assertTrue(result['has_doctype'], "experience.html missing DOCTYPE declaration")
        self.assertTrue(result['has_html'], "experience.html missing <html> tag")
        self.assertTrue(result['has_head'], "experience.html missing <head> tag")
        self.assertTrue(result['has_body'], "experience.html missing <body> tag")
        self.assertTrue(result['valid'], f"experience.html has HTML errors: {result['errors']}")

    def test_education_html_valid(self):
        """Test that education.html is valid HTML."""
        result = parse_html_file(BASE_DIR / 'education.html')
        self.assertTrue(result['has_doctype'], "education.html missing DOCTYPE declaration")
        self.assertTrue(result['has_html'], "education.html missing <html> tag")
        self.assertTrue(result['has_head'], "education.html missing <head> tag")
        self.assertTrue(result['has_body'], "education.html missing <body> tag")
        self.assertTrue(result['valid'], f"education.html has HTML errors: {result['errors']}")

    def test_others_html_valid(self):
        """Test that others.html is valid HTML."""
        result = parse_html_file(BASE_DIR / 'others.html')
        self.assertTrue(result['has_doctype'], "others.html missing DOCTYPE declaration")
        self.assertTrue(result['has_html'], "others.html missing <html> tag")
        self.assertTrue(result['has_head'], "others.html missing <head> tag")
        self.assertTrue(result['has_body'], "others.html missing <body> tag")
        self.assertTrue(result['valid'], f"others.html has HTML errors: {result['errors']}")


class TestNavigationLinks(unittest.TestCase):
    """Test that all navigation links are present and correct on each page."""

    def _check_nav_links(self, filename):
        """Helper to check navigation links for a file."""
        result = parse_html_file(BASE_DIR / filename)

        # Check that nav element exists
        self.assertTrue(result['has_nav'], f"{filename} missing <nav> element")

        # Check that all expected links are present
        for expected_href, expected_text in EXPECTED_NAV_LINKS.items():
            self.assertIn(
                expected_href,
                result['nav_links'],
                f"{filename} missing navigation link to {expected_href}"
            )
            self.assertEqual(
                result['nav_links'].get(expected_href),
                expected_text,
                f"{filename} has wrong text for link {expected_href}"
            )

    def test_index_nav_links(self):
        """Test that index.html has all navigation links."""
        self._check_nav_links('index.html')

    def test_experience_nav_links(self):
        """Test that experience.html has all navigation links."""
        self._check_nav_links('experience.html')

    def test_education_nav_links(self):
        """Test that education.html has all navigation links."""
        self._check_nav_links('education.html')

    def test_others_nav_links(self):
        """Test that others.html has all navigation links."""
        self._check_nav_links('others.html')


class TestCSSLinking(unittest.TestCase):
    """Test that CSS file is properly linked in all HTML files."""

    def _check_css_link(self, filename):
        """Helper to check CSS link for a file."""
        result = parse_html_file(BASE_DIR / filename)
        self.assertIn(
            'styles.css',
            result['css_links'],
            f"{filename} is not linking to styles.css"
        )

        # Also verify the CSS file exists
        css_path = BASE_DIR / 'styles.css'
        self.assertTrue(css_path.exists(), "styles.css file does not exist")

    def test_index_css_link(self):
        """Test that index.html links to styles.css."""
        self._check_css_link('index.html')

    def test_experience_css_link(self):
        """Test that experience.html links to styles.css."""
        self._check_css_link('experience.html')

    def test_education_css_link(self):
        """Test that education.html links to styles.css."""
        self._check_css_link('education.html')

    def test_others_css_link(self):
        """Test that others.html links to styles.css."""
        self._check_css_link('others.html')


class TestRequiredSections(unittest.TestCase):
    """Test that required sections exist on each page."""

    def test_index_has_cards(self):
        """Test that index.html has card sections."""
        result = parse_html_file(BASE_DIR / 'index.html')
        self.assertGreater(
            result['card_count'], 0,
            "index.html should have at least one .card section"
        )

    def test_experience_has_cards(self):
        """Test that experience.html has card sections."""
        result = parse_html_file(BASE_DIR / 'experience.html')
        self.assertGreater(
            result['card_count'], 0,
            "experience.html should have at least one .card section"
        )

    def test_education_has_cards(self):
        """Test that education.html has card sections."""
        result = parse_html_file(BASE_DIR / 'education.html')
        self.assertGreater(
            result['card_count'], 0,
            "education.html should have at least one .card section"
        )

    def test_others_has_cards(self):
        """Test that others.html has card sections."""
        result = parse_html_file(BASE_DIR / 'others.html')
        self.assertGreater(
            result['card_count'], 0,
            "others.html should have at least one .card section"
        )

    def test_all_pages_have_navigation(self):
        """Test that all pages have navigation."""
        for filename in HTML_FILES:
            result = parse_html_file(BASE_DIR / filename)
            self.assertTrue(
                result['has_nav'],
                f"{filename} is missing navigation element"
            )

    def test_all_pages_have_main(self):
        """Test that all pages have a main content area."""
        for filename in HTML_FILES:
            result = parse_html_file(BASE_DIR / filename)
            self.assertTrue(
                result['has_main'],
                f"{filename} is missing <main> element"
            )


class TestCSSContent(unittest.TestCase):
    """Test that CSS file contains expected styles."""

    def setUp(self):
        """Load CSS content."""
        with open(BASE_DIR / 'styles.css', 'r', encoding='utf-8') as f:
            self.css_content = f.read()

    def test_css_has_nav_styles(self):
        """Test that CSS has navigation styles."""
        self.assertIn('nav', self.css_content, "CSS should contain nav styles")

    def test_css_has_card_styles(self):
        """Test that CSS has card styles."""
        self.assertIn('.card', self.css_content, "CSS should contain .card styles")

    def test_css_has_main_styles(self):
        """Test that CSS has main content styles."""
        self.assertIn('main', self.css_content, "CSS should contain main styles")

    def test_css_not_empty(self):
        """Test that CSS file is not empty."""
        self.assertGreater(
            len(self.css_content.strip()), 100,
            "CSS file appears to be nearly empty"
        )


class TestCrossPageConsistency(unittest.TestCase):
    """Test consistency across all pages."""

    def test_all_nav_links_are_valid_files(self):
        """Test that all navigation links point to existing files."""
        for html_file in HTML_FILES:
            result = parse_html_file(BASE_DIR / html_file)
            for nav_href in result['nav_links'].keys():
                target_file = BASE_DIR / nav_href
                self.assertTrue(
                    target_file.exists(),
                    f"{html_file} has nav link to non-existent file: {nav_href}"
                )

    def test_consistent_nav_structure(self):
        """Test that all pages have the same navigation structure."""
        nav_structures = {}
        for html_file in HTML_FILES:
            result = parse_html_file(BASE_DIR / html_file)
            # Sort the nav links for comparison
            nav_structures[html_file] = sorted(result['nav_links'].keys())

        # Compare all structures to the first one
        first_file = HTML_FILES[0]
        first_structure = nav_structures[first_file]

        for html_file in HTML_FILES[1:]:
            self.assertEqual(
                first_structure,
                nav_structures[html_file],
                f"Navigation structure differs between {first_file} and {html_file}"
            )


if __name__ == '__main__':
    # Run tests with verbosity
    unittest.main(verbosity=2)
