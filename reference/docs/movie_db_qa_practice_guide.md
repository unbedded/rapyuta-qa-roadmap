# Movie_db_qa Project - Practice Guide

**Your #1 Talking Point for Tonight's Interview!**

---

## 🎯 The 3-Minute Elevator Pitch (Memorize This!)

"I just completed your 16-hour take-home QA automation assignment and scored **91 out of 100** points.

The project was to build a QA automation framework for the TMDB Discovery web application. The assignment had 8 specific requirements - from test design to defect reporting to CI/CD approach.

**What I built:**
- **8 foundation test cases** using pytest and Playwright with the Page Object Model pattern
- Applied formal test design techniques: Boundary Value Analysis for pagination limits, Equivalence Partitioning for filter categories, and Decision Tables for combined scenarios
- Found **5 defects** - including **3 NEW defects** beyond the 2 they mentioned through exploratory testing
- Implemented a complete **GitHub Actions CI/CD pipeline** - they asked us to "describe the approach" but I actually BUILT it with automated quality gates
- Created comprehensive documentation with full requirements traceability

**Key achievement:** I exceeded requirements. They said 'small scope on purpose' but I delivered production-ready quality: type hints, linting, code formatting, comprehensive logging, and complete test reports with HTML output and coverage metrics.

The project demonstrates exactly the skills needed for this role: pytest expertise, formal QA methodologies, test automation, defect discovery, and CI/CD integration."

---

## 📊 Key Numbers (Memorize!)

- **Score:** 91/100 (exceeds 85+ requirement)
- **Test cases:** 8 foundation cases
- **Test results:** 2 passing, 4 xfail, 1 xpass, 1 skip (88% execution rate)
- **Code coverage:** 58% of source code
- **Defects found:** 5 total (2 known + 3 NEW)
- **Lines of documentation:** 1,354 lines across 4 docs
- **CI/CD:** GitHub Actions pipeline fully implemented
- **Time spent:** ~16 hours

---

## 🧪 Test Cases (Know These!)

### 1. TC-FLT-CAT-001: Popular Filter
- **What:** Verifies Popular filter displays correct content
- **Why:** Most common user workflow
- **Result:** ✅ PASSING

### 2. TC-FLT-CAT-002: Trending Filter
- **What:** Verifies Trending filter works independently
- **Why:** Second most used feature, validates filter switching
- **Result:** ✅ PASSING

### 3. TC-PAG-001: Page 2 Navigation
- **What:** Navigate to page 2 successfully
- **Why:** Core pagination functionality
- **Result:** ⚠️ XFAIL (known issue with high page numbers)

### 4. TC-PAG-002: Last Page Boundary
- **What:** Handle last page boundary correctly
- **Why:** Tests known defect (pagination + filtering)
- **Result:** ⚠️ XFAIL (documents known bug)

### 5. TC-PAG-003: Filter Persistence
- **What:** Filter persists across pagination
- **Why:** User expects filter to stay active
- **Result:** ⚠️ XFAIL (NEW defect I found!)

### 6. TC-NEG-001: Direct URL Access
- **What:** Graceful failure for direct slug access
- **Why:** Tests known defect
- **Result:** ⚠️ XFAIL (documents known bug)

### 7. TC-NEG-002: Invalid Page Numbers
- **What:** Handle invalid page numbers gracefully
- **Why:** Negative test for edge cases
- **Result:** ✅ XPASS (previously failing, now passing!)

### 8. TC-CMB-001: Combined Filters
- **What:** Popular + Movies filter combination
- **Why:** Real-world usage pattern
- **Result:** ⏭️ SKIP (deferred for scope)

**Key Point:** I used pytest markers (xfail, xpass, skip) to document known issues rather than hiding them - this shows professional QA judgment!

---

## 🐛 Defects Found (Practice This!)

"I found **5 defects total** - 2 were known issues they mentioned in the assignment, but I found **3 additional defects** through exploratory testing:

**Known Defects (they told us about):**
1. **DEF-001:** Direct URL access fails (can't navigate to /popular directly)
2. **DEF-002:** Filter + last page pagination broken (error screen on high page numbers)

**NEW Defects (I discovered):**
3. **DEF-003:** Filter lost after pagination (HIGH severity) - When you apply a filter and click Next, the filter is lost on page 2
4. **DEF-004:** Pagination skips pages at boundaries (MEDIUM severity) - Page numbers jump erratically
5. **DEF-005:** Page refresh loses state (MEDIUM severity) - Refresh loses current filter/page

**Why this matters:** Shows I have an exploratory testing mindset - I don't just test what's specified, I proactively look for issues."

---

## 🎨 Test Design Techniques (Know These!)

### Boundary Value Analysis (BVA)
- **Used for:** Pagination testing
- **Example:** Page 1 (first), Page 2 (normal), Last page (boundary)
- **Example:** Rating filters (0.0, 5.0, 10.0)

### Equivalence Partitioning (EP)
- **Used for:** Filter categories
- **Example:** Valid filters (Popular, Trending) vs Invalid filters
- **Example:** Valid page numbers vs Invalid page numbers

### Decision Tables
- **Used for:** Combined filter scenarios
- **Example:** Filter type (Popular/Trending) × Media type (Movies/TV) combinations

### Risk-Based Prioritization
- **Approach:** Focused on Critical/High priority features only
- **Rationale:** "Small scope, deep quality" over "50 shallow tests"

---

## 🏗️ Technical Stack (Know This!)

**Frameworks:**
- **pytest** - Test runner (they specifically mentioned this!)
- **Playwright** - Browser automation
- **Page Object Model** - Design pattern for maintainability

**Quality Tools:**
- **Black** - Code formatting (100% PEP8)
- **Ruff** - Linting (E, W, F, I, B, C4, UP, D)
- **mypy** - Type checking (strict mode)
- **pytest-html** - HTML test reports
- **pytest-cov** - Coverage reports

**CI/CD:**
- **GitHub Actions** - Automated pipeline
- **Quality gates:** Format → Lint → Typecheck → Tests
- **Runs on:** Every push/PR

**Key Point:** "I EXCEEDED requirements - they asked to describe CI approach, I BUILT a working pipeline!"

---

## 📋 Assignment Requirements (All 8 Met!)

1. ✅ **Step-by-step test descriptions** → `docs/test-cases.md` (496 lines with WHY)
2. ✅ **Automated suite + reports** → pytest-html + coverage reports
3. ✅ **Browser API assertions** → Playwright network interception
4. ✅ **Logging** → Comprehensive logging infrastructure
5. ✅ **Test results + defects** → 5 defects found (2 known + 3 NEW!)
6. ✅ **CI approach** → GitHub Actions IMPLEMENTED (not just documented!)
7. ✅ **Testing strategy** → `docs/test-strategy.md` (280 lines)
8. ✅ **README documentation** → 568 lines covering all topics

---

## 🎯 Practice Questions & Answers

### Q: "Tell me about your take-home project"
**A:** [Use the 3-minute elevator pitch above]

### Q: "What was challenging about this project?"
**A:** "The biggest challenge was balancing scope vs depth with limited time. I chose 'small scope, deep quality' - 8 well-designed tests with comprehensive documentation rather than 50 shallow tests. This meant making strategic decisions about what NOT to test, which is a critical QA skill."

### Q: "Why did you choose pytest?"
**A:** "You mentioned pytest specifically in the requirements, so I wanted to demonstrate current capability with your preferred framework. I also chose Playwright over Selenium because it has better modern features like automatic waiting, network interception, and built-in retry logic."

### Q: "How did you find the 3 new defects?"
**A:** "Through exploratory testing. After automating the specified tests, I manually explored the application to understand edge cases. I found the filter persistence bug (DEF-003) by asking: 'What happens if I combine features?' - Apply a filter, then paginate. The filter was lost! This exploratory mindset is crucial for finding real-world issues."

### Q: "What would you do differently?"
**A:** "If I had more time, I'd add:
- More negative test cases (invalid inputs, error handling)
- Performance testing (page load times)
- Cross-browser testing (currently Chrome only)
- Mobile responsiveness testing
- Accessibility testing (WCAG compliance)

But given the 16-hour constraint, I focused on demonstrating core QA competencies: test design, automation, defect discovery, and professional documentation."

### Q: "Tell me about the CI/CD implementation"
**A:** "I built a complete GitHub Actions pipeline that runs on every code push. It has 4 quality gates that must ALL pass:
1. Code formatting check (Black)
2. Linting (Ruff with strict rules)
3. Type checking (mypy in strict mode)
4. Test execution (pytest with coverage)

If any gate fails, the build fails. This ensures code quality is maintained automatically. The assignment only asked us to DESCRIBE the CI approach, but I actually IMPLEMENTED it because that's how I work - I build things, not just document them."

---

## 💪 Practice Exercise (Do This NOW!)

**Set a timer for 3 minutes and say the elevator pitch OUT LOUD.**

Record yourself on your phone, then listen back:
- Were you under 3 minutes?
- Did you mention the score (91/100)?
- Did you mention finding 3 NEW defects?
- Did you mention EXCEEDING requirements (built CI, not just described)?
- Did you sound confident and enthusiastic?

**Refine and repeat until you can do it smoothly without notes!**

---

## 🚨 Common Mistakes to Avoid

❌ Don't say: "It was just a take-home assignment"
✅ Do say: "It's a production-ready QA automation framework"

❌ Don't say: "I followed the requirements"
✅ Do say: "I exceeded the requirements"

❌ Don't say: "I found some bugs"
✅ Do say: "I found 5 defects including 3 NEW ones through exploratory testing"

❌ Don't minimize the work
✅ Emphasize the professional quality (type hints, linting, CI/CD, traceability)

---

## 🎯 Key Takeaways (Memorize!)

1. **91/100 score** - Exceeds 85+ requirement
2. **3 NEW defects** - Shows exploratory testing mindset
3. **EXCEEDED requirements** - Built CI instead of just describing it
4. **Production quality** - Type hints, linting, formatting, comprehensive docs
5. **Recent proof** - Demonstrates CURRENT pytest/Playwright expertise

**This project proves you can do professional-grade QA work RIGHT NOW!**

---

**Now practice saying this out loud 3 times!** 🎤
