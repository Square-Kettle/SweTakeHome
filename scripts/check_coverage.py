#!/usr/bin/env python3
"""
Test Coverage Checker for Takehome Assessment Evaluation

This script runs pytest with coverage and calculates the test coverage score
for the rubric evaluation. Coverage thresholds:
- <10%: 0 points
- 10-30%: 1 point (if most core components covered)
- ≥30%: 2 points (if most components covered)

Usage:
    python scripts/check_coverage.py

Requirements:
    - pytest: pip install pytest pytest-cov
    - Tests should be in unit_test/ directory
    - Source code should be in src/ directory
"""

import sys
import os
import subprocess
import re
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent
SRC_DIR = PROJECT_ROOT / "src"
TEST_DIR = PROJECT_ROOT / "unit_test"
COVERAGE_THRESHOLD_MIN = 10.0  # 10% minimum for any points
COVERAGE_THRESHOLD_HIGH = 30.0  # 30% coverage for 2 points


def check_dependencies():
    """Check if required packages are installed."""
    try:
        import pytest
        import coverage
    except ImportError:
        print("ERROR: Required packages not installed.")
        print("Please install: pip install pytest pytest-cov")
        return False
    
    # Check if the project package is installed (helps with imports)
    try:
        # Try importing one of the main modules to see if package is installed
        import backtest
        import data
        import viz
    except ImportError:
        print("WARNING: Project modules not found in Python path.")
        print("This might cause import errors in tests.")
        print("Consider installing the package in editable mode: pip install -e .")
        print("Continuing anyway...\n")
    
    return True


def run_coverage():
    """Run pytest with coverage and return the coverage percentage."""
    if not TEST_DIR.exists():
        print(f"WARNING: Test directory not found: {TEST_DIR}")
        print("No tests to run. Coverage score: 0 points")
        return None, 0

    # Change to project root for running tests
    original_cwd = Path.cwd()
    os.chdir(PROJECT_ROOT)

    try:
        # Run pytest with coverage
        # --cov=src: Coverage for src directory
        # --cov-report=term-missing: Show missing lines
        # --cov-report=term: Show summary
        cmd = [
            sys.executable, "-m", "pytest",
            str(TEST_DIR),
            "--cov=src",
            "--cov-report=term-missing",
            "--cov-report=term",
            "-v"
        ]

        print("Running tests with coverage...")
        print(f"Command: {' '.join(cmd)}\n")

        # Set PYTHONPATH to include project root so imports work
        env = os.environ.copy()
        pythonpath = str(PROJECT_ROOT)
        if 'PYTHONPATH' in env:
            env['PYTHONPATH'] = f"{pythonpath}:{env['PYTHONPATH']}"
        else:
            env['PYTHONPATH'] = pythonpath

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT,
            env=env
        )

        # Print test output
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)

        # Check for import errors
        if result.returncode != 0:
            if "ModuleNotFoundError" in result.stderr or "ImportError" in result.stderr:
                print("\n" + "=" * 60)
                print("WARNING: Import errors detected!")
                print("=" * 60)
                print("The tests failed to import modules. This might be because:")
                print("1. The package is not installed in editable mode")
                print("   Try: pip install -e .")
                print("2. Dependencies are missing")
                print("   Try: pip install -r requirements.txt")
                print("3. PYTHONPATH is not set correctly")
                print("\nAttempting to continue with coverage calculation...")
                print("=" * 60 + "\n")

        # Parse coverage percentage from output
        coverage_percent = parse_coverage_percentage(result.stdout)

        return coverage_percent, calculate_score(coverage_percent)

    except Exception as e:
        print(f"ERROR: Failed to run coverage: {e}", file=sys.stderr)
        return None, 0
    finally:
        os.chdir(original_cwd)


def parse_coverage_percentage(output):
    """Parse coverage percentage from pytest-cov output."""
    # Look for the coverage summary line
    # Example: "TOTAL                         1234    567    890    54%"
    # or: "TOTAL   1234    567    890    54%"
    patterns = [
        r"TOTAL\s+\d+\s+\d+\s+\d+\s+(\d+(?:\.\d+)?)%",
        r"TOTAL.*?(\d+(?:\.\d+)?)%",
    ]

    for pattern in patterns:
        match = re.search(pattern, output)
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                continue

    # Alternative: try to find in coverage report file
    # Coverage might write to .coverage or htmlcov
    print("WARNING: Could not parse coverage percentage from output.")
    print("Attempting to read from coverage report...")
    
    # Try reading from terminal output more carefully
    lines = output.split('\n')
    for line in lines:
        if 'TOTAL' in line and '%' in line:
            # Extract percentage
            percent_match = re.search(r'(\d+(?:\.\d+)?)%', line)
            if percent_match:
                try:
                    return float(percent_match.group(1))
                except ValueError:
                    continue

    return None


def calculate_score(coverage_percent):
    """Calculate rubric score based on coverage percentage.
    
    Note: This provides a baseline score based on coverage percentage.
    Final score may be adjusted by reviewer based on:
    - Whether most core components are covered (for 1 point)
    - Whether most components are covered (for 2 points)
    - Quality and meaningfulness of test improvements
    """
    if coverage_percent is None:
        print("\nCould not determine coverage percentage.")
        print("Score: 0 points (unable to verify coverage)")
        return 0

    if coverage_percent >= COVERAGE_THRESHOLD_HIGH:
        print(f"\n✓ Coverage: {coverage_percent:.1f}% (≥ {COVERAGE_THRESHOLD_HIGH}%)")
        print("Recommended Score: 2 points")
        print("NOTE: Reviewer should verify that most components are covered")
        return 2
    elif coverage_percent >= COVERAGE_THRESHOLD_MIN:
        print(f"\n✓ Coverage: {coverage_percent:.1f}% (≥ {COVERAGE_THRESHOLD_MIN}% but < {COVERAGE_THRESHOLD_HIGH}%)")
        print("Recommended Score: 1 point")
        print("NOTE: Reviewer should verify that most core components are covered")
        return 1
    else:
        print(f"\n✗ Coverage: {coverage_percent:.1f}% (< {COVERAGE_THRESHOLD_MIN}%)")
        print("Score: 0 points")
        print("NOTE: Coverage below 10% or no meaningful test improvements")
        return 0


def main():
    """Main entry point."""
    print("=" * 60)
    print("Test Coverage Checker for Takehome Evaluation")
    print("=" * 60)
    print()

    # Check dependencies
    if not check_dependencies():
        sys.exit(1)

    # Check if source directory exists
    if not SRC_DIR.exists():
        print(f"ERROR: Source directory not found: {SRC_DIR}")
        sys.exit(1)

    # Run coverage
    coverage_percent, score = run_coverage()

    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    if coverage_percent is not None:
        print(f"Coverage: {coverage_percent:.1f}%")
    else:
        print("Coverage: Unable to determine")
    print(f"Rubric Score: {score} points (out of 2)")
    if score == 1:
        print(f"Note: Score of 1 point indicates coverage between {COVERAGE_THRESHOLD_MIN}-{COVERAGE_THRESHOLD_HIGH}%")
        print("      Reviewer should verify most core components are covered")
    elif score == 2:
        print(f"Note: Score of 2 points indicates coverage ≥{COVERAGE_THRESHOLD_HIGH}%")
        print("      Reviewer should verify most components are covered")
    print("=" * 60)

    return score


if __name__ == "__main__":
    import os
    sys.exit(0 if main() >= 0 else 1)

