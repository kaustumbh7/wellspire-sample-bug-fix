# Bug Hunt FastAPI - Scoring Rubric

## Overview

This document provides a clear scoring rubric for evaluating candidates' performance on the Bug Hunt FastAPI debugging task.

## Scoring Weights

### 1. Problem Discovery & Triage (30%)

**Weight: 30%**

**Excellent (25-30 points):**

- Systematically identifies all major bugs
- Prioritizes bugs by severity and impact
- Uses debugging tools effectively (logs, debugger, etc.)
- Demonstrates understanding of root causes

**Good (20-24 points):**

- Finds most bugs but may miss some subtle ones
- Shows good debugging methodology
- Understands most root causes

**Fair (15-19 points):**

- Finds obvious bugs but misses complex ones
- Basic debugging approach
- Limited understanding of root causes

**Poor (0-14 points):**

- Finds only surface-level issues
- No systematic approach
- Little understanding of underlying problems

### 2. Use of AI Tooling Efficiently (20%)

**Weight: 20%**

**Excellent (18-20 points):**

- Uses AI tools strategically and effectively
- Documents AI assistance clearly in FIXES.md
- Shows understanding of AI suggestions
- Combines AI help with independent analysis

**Good (15-17 points):**

- Uses AI tools appropriately
- Good documentation of AI usage
- Shows some independent thinking

**Fair (12-14 points):**

- Basic use of AI tools
- Limited documentation
- Over-reliance on AI without understanding

**Poor (0-11 points):**

- Ineffective or no use of AI tools
- No documentation of AI assistance
- Blind copying of AI suggestions

### 3. Quality of Code Fixes and Tests (30%)

**Weight: 30%**

**Excellent (25-30 points):**

- Fixes are correct and robust
- Code follows best practices
- Proper error handling
- Security considerations addressed
- Clean, readable code

**Good (20-24 points):**

- Most fixes are correct
- Generally follows best practices
- Some security awareness
- Code is mostly clean

**Fair (15-19 points):**

- Fixes work but may have issues
- Basic code quality
- Limited security considerations
- Some code quality issues

**Poor (0-14 points):**

- Fixes are incorrect or incomplete
- Poor code quality
- No security considerations
- Unreadable or buggy code

### 4. Tests & CI (10%)

**Weight: 10%**

**Excellent (9-10 points):**

- All tests pass
- May add additional tests
- Understands test failures
- Good test coverage

**Good (7-8 points):**

- Most tests pass
- Basic understanding of tests
- Some test improvements

**Fair (5-6 points):**

- Some tests pass
- Limited test understanding
- Basic test fixes

**Poor (0-4 points):**

- Tests still failing
- No understanding of test framework
- No test improvements

### 5. Communication & Write-up (10%)

**Weight: 10%**

**Excellent (9-10 points):**

- Clear, comprehensive FIXES.md
- Well-documented AI tool usage
- Professional communication
- Shows deep understanding

**Good (7-8 points):**

- Good documentation
- Clear communication
- Shows understanding

**Fair (5-6 points):**

- Basic documentation
- Some communication issues
- Limited understanding shown

**Poor (0-4 points):**

- Poor or missing documentation
- Unclear communication
- No understanding demonstrated

## Bonus Points (Optional)

### Additional Improvements (+5 points)

- Implements security enhancements beyond bug fixes
- Adds comprehensive logging
- Improves performance
- Adds monitoring/observability
- Implements additional features

### Code Quality (+3 points)

- Excellent code organization
- Comprehensive documentation
- Type hints throughout
- Comprehensive error handling

### Testing Excellence (+3 points)

- Adds comprehensive test coverage
- Implements integration tests
- Adds performance tests
- Implements test automation

## Total Score Calculation

**Maximum Score: 100 points + 11 bonus points = 111 points**

**Grade Scale:**

- A+ (95-111): Exceptional performance
- A (90-94): Excellent performance
- B+ (85-89): Very good performance
- B (80-84): Good performance
- C+ (75-79): Satisfactory performance
- C (70-74): Adequate performance
- D (60-69): Below expectations
- F (0-59): Unsatisfactory performance

## Evaluation Notes

### Red Flags (Automatic deductions)

- Security vulnerabilities left unaddressed (-10 points)
- No documentation of AI tool usage (-5 points)
- Code that introduces new bugs (-15 points)
- No understanding of the fixes made (-20 points)

### Positive Indicators

- Asks clarifying questions about requirements
- Demonstrates understanding of business impact
- Considers edge cases and error scenarios
- Shows initiative in improving the codebase
- Documents thought process clearly

## Interview Follow-up Questions

After the candidate completes the task, consider asking:

1. **Technical Deep-dive:**

   - "Walk me through how you identified the race condition bug"
   - "What would you do to prevent SQL injection in a production environment?"
   - "How would you monitor this application in production?"

2. **Problem-solving Approach:**

   - "What was your debugging strategy?"
   - "How did you prioritize which bugs to fix first?"
   - "What tools did you find most helpful?"

3. **AI Tool Usage:**

   - "How did AI tools help you in this process?"
   - "What would you do differently if you couldn't use AI?"
   - "How do you validate AI suggestions?"

4. **Production Readiness:**

   - "What additional improvements would you make for production?"
   - "How would you handle this application at scale?"
   - "What monitoring and alerting would you implement?"

5. **Learning and Growth:**
   - "What was the most challenging bug to fix?"
   - "What did you learn from this exercise?"
   - "How would you approach debugging in a real production incident?"
