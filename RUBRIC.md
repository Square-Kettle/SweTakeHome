# Evaluation Rubric for Takehome Assessment

## Scoring Categories

### 1. Unit Testing (2 points maximum)

Evaluate the improvement in test coverage and quality of unit tests.

**Scoring (not absolute, can be up for discretion):**
- **0 points:** Coverage below 10% of the codebase overall (including whats newly added) or no meaningful test improvements. 
- **1 point:** Coverage between 10% and <30% overall, but most core components are covered.
- **2 points:** Coverage ≥ 30%, and have most components covered.

**How to Evaluate:**
1. Run the automated coverage checker: `python scripts/check_coverage.py`
2. The script will output the coverage percentage and recommended score
3. Inspect through the detailed coverage output for each file. Do not focus on the overall coverage, but rather, check whether the core functional components are covered. (Keep in mind that core components can be added by the candidate as well.)
4. Review the quality of tests:
   - Are tests well-structured and readable?
   - Do tests cover edge cases?
   - Are tests maintainable and follow best practices?

**Notes:**
- Focus on improvement, not absolute coverage numbers
- Quality matters as much as quantity

---

### 2. Documentation/Examples

**Objective:** Evaluate the number and quality of examples added to `examples/`.

**Scoring:**
- Each well-documented example earns **1 point**
- Quality assessment (1-3 scale):
  - **1 point (Basic):** Example works but lacks explanation or context
  - **2 points (Good):** Example is clear, documented, and demonstrates functionality
  - **3 points (Excellent):** Example is comprehensive, well-explained, includes edge cases, and adds real value

**How to Evaluate:**
1. Count the number of new examples added (notebooks or other documentation)
2. For each example, assess quality on the 1-3 scale
3. Award 1 point per example that meets at least quality level 2
4. Examples that are quality level 1 may still earn points if they demonstrate effort

**Notes:**
- Quality is **more important** than quantity
- Well-documented examples should include:
  - Clear explanations
  - Context and use cases
  - Expected outputs
  - Proper formatting and structure

---

### 3. Code Organization (1-3 points)

Evaluate the structural improvements and refactoring efforts.

**Scoring:**
- **1 point (Minimal changes):** Minor improvements, basic cleanup, minimal refactoring
- **2 points (Finishing what's required):** Meaningful refactoring, better structure, addresses the suggested improvements
- **3 points (Beating expectations):** Significant improvements, excellent organization, goes beyond requirements, demonstrates strong software engineering principles

**How to Evaluate:**
1. Review the overall code structure and organization
2. Look for:
   - Separation of concerns
   - Code reusability
   - Clear module boundaries
   - Improved maintainability
   - Better naming conventions
   - Reduced code duplication
3. Compare against baseline structure

**Notes:**
- This is **subjective** but should reflect clear improvement
- Consider the complexity and impact of changes
- Look for thoughtful design decisions

---

### 4. Visualization (3 points)

Evaluate completion of the streaming backtest results feature.

**Scoring:**
- **0 points:** No work on visualization streaming
- **1 point:** Partial implementation or basic attempt
- **2 points:** Functional implementation with some limitations
- **3 points:** Complete, working implementation of streaming backtest results

**How to Evaluate:**
1. Test the visualization feature
2. Verify that backtest results stream as the backtest runs
3. Check for:
   - Real-time updates
   - Proper data flow
   - User experience quality
   - Error handling

**Notes:**
- The requirement that states: "Doesn't stream backtest result as backtest is running" should be fixed
- Consider both functionality and user experience

---

### 5. Hidden Issues 

**Objective:** Evaluate discovery and resolution of intentionally hidden bugs and issues.

**Scoring Formula:**
- **Points per issue = Severity (0-2) + Efficacy (0-2)**
- Possible scores: 1 to 4 points per issue

**Severity Scale:**
- **0 point:** The issue is marginal or irrelevant (text / color changes, logging, etc)
- **1 point (Minor):** Cosmetic issues, minor bugs, small inefficiencies
- **2 points (Major):** Significant bugs, data integrity issues, performance problems, logic errors

**Efficacy Scale:**
- **0 point:** Issue identified but solution is incomplete.
- **1 point (Partial):** Issue identified, solution is logic complete but non-functional, or fix has limitations
- **2 points (Complete):** Issue fully resolved with a robust, well-implemented solution

**How to Evaluate:**
1. Review the submission for discovered issues
2. For each issue found:
   - Assess severity (0 - 2)
   - Assess efficacy of solution (0 - 2)
   - Calculate points: severity + efficacy
3. Document each issue in the scoring template

**Notes:**
- Issues should be non-obvious (not in the "Suggested Starting Points")
- Look for issues discovered through:
   - Running backtests with different parameters
   - Observing backtest behavior
   - Analyzing output data and visualizations
   - Edge cases and specific scenarios
- **Quality** of fix matters as much as discovery

---

### 6. Additional Points (0-3 points)

**Objective:** Recognize exceptional work that goes above and beyond.

**Scoring:**
- **0 points:** Standard submission
- **1-2 points:** Notable improvements, creative solutions, or extra polish
- **3 points:** Exceptional work demonstrating outstanding engineering skills

**How to Evaluate:**
Consider:
- Future works / insights pointed out in the documentation
- Creative problem-solving approaches
- Exceptional code quality
- Innovative features or improvements
- Outstanding documentation
- Performance optimizations
- Additional testing beyond requirements
- Thoughtful design patterns
- Professional-level engineering practices

**Notes:**
- This is discretionary, use sparingly - reserve for truly exceptional submissions
- Should reflect work that significantly exceeds expectations

---

## Reviewer Scoring Grid

Use the table below to record scores and comments for each category:

| Category | Points Awarded | Max Points | Comments |
|----------|---------------|------------|----------|
| **Testing** | ___ | 2 | |
| **Documentation/Examples** | | | |
| - Example 1: [name] | ___ | 1 | Quality: ___/3 |
| - Example 2: [name] | ___ | 1 | Quality: ___/3 |
| - Example 3: [name] | ___ | 1 | Quality: ___/3 |
| - (Add rows as needed) | | | |
| **Code Organization** | ___ | 3 | |
| **Visualization** | ___ | 3 | |
| **Hidden Issues** | | | |
| - Issue 1: [description] | ___ | 4 | Severity: ___, Efficacy: ___ |
| - Issue 2: [description] | ___ | 4 | Severity: ___, Efficacy: ___ |
| - (Add rows as needed) | | | |
| **Additional Points** | ___ | 3 | |
| **TOTAL SCORE** | ___ | | |

### Scoring Instructions

1. **Testing:** Run `python scripts/check_coverage.py` and record the output score
2. **Documentation:** List each example, assess quality (1-3), award 1 point per quality ≥2 example
3. **Code Organization:** Choose 1, 2, or 3 based on improvement level
4. **Visualization:** Test the feature and award 0-3 points
5. **Hidden Issues:** For each issue, record severity (1-2), efficacy (1-2), and calculated points
6. **Additional:** Award 0-3 points based on exceptional work

## Evaluation Tips

1. **Be Consistent:** Use the same standards across all submissions
2. **Document Everything:** Comments help justify scores and provide feedback
3. **Consider Context:** A 2-hour submission vs. a 4-hour submission may have different expectations
4. **Focus on Quality:** Better to do fewer things well than many things poorly
5. **Look for Intent:** Sometimes partial solutions show good problem-solving even if incomplete
6. **Check Git History:** Commits can show thought process and approach

## Automated Tools

### Coverage Checker

Run the automated test coverage checker:
```bash
python scripts/check_coverage.py
```

This script will:
- Run pytest with coverage
- Calculate overall coverage percentage
- Output the recommended score (0 or 2 points)
- Generate a detailed coverage report

**Prerequisites:**
- pytest installed: `pip install pytest pytest-cov`
- Tests should be in `unit_test/` directory
- Source code should be in `src/` directory

---

## Total Score Calculation

The maximum possible score varies based on:
- Number of examples added (1 point each)
- Number of hidden issues found and fixed (1-4 points each)
- Additional discretionary points (0-3 points)

**Fixed Maximum Points:**
- Testing: 2 points
- Code Organization: 3 points
- Visualization: 3 points
- **Subtotal: 8 points**

**Variable Points:**
- Documentation/Examples: 1 point per example (unlimited)
- Hidden Issues: 1-4 points per issue (unlimited)
- Additional: 0-3 points

**Typical Range:** Most submissions will score between 10-25 points, with exceptional submissions potentially scoring higher.

