#!/usr/bin/env python3
"""
Simple test runner script.

Usage:
    python3 run_tests.py

Or make it executable and run directly:
    chmod +x run_tests.py
    ./run_tests.py
"""

import sys
import unittest
from pathlib import Path

# Add the parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from test_website import (
    TestHTMLFilesExist,
    TestHTMLValidity,
    TestNavigationLinks,
    TestCSSLinking,
    TestRequiredSections,
    TestCSSContent,
    TestCrossPageConsistency
)


def run_all_tests():
    """Run all test suites and print results."""
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    test_classes = [
        TestHTMLFilesExist,
        TestHTMLValidity,
        TestNavigationLinks,
        TestCSSLinking,
        TestRequiredSections,
        TestCSSContent,
        TestCrossPageConsistency
    ]

    for test_class in test_classes:
        tests = loader.loadTestsFromTestCase(test_class)
        suite.addTests(tests)

    # Run tests with verbosity
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return exit code based on test results
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(run_all_tests())
