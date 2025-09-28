# Interviewer Hints - Bug Hunt FastAPI

## Progressive Hint System

Each bug has 3 levels of hints. Use them progressively as the candidate struggles.

---

## Bug #1: Plaintext Password Storage

### Hint 1 (Subtle)

"Have you checked how passwords are stored in the database?"

### Hint 2 (Pointed)

"The user creation endpoint might not be hashing passwords properly. Check the database after creating a user."

### Hint 3 (Reveal)

"Look at `app/api/users.py` line 35. The password is stored directly instead of being hashed. The test `test_password_hashing` will fail."

---

## Bug #2: SQL Injection Vulnerability

### Hint 1 (Subtle)

"Try searching for items with some special characters in the query."

### Hint 2 (Pointed)

"The search functionality in items might be vulnerable to SQL injection. Check how the query is constructed."

### Hint 3 (Reveal)

"In `app/api/items.py` line 25, the search query uses string formatting directly into SQL. This is vulnerable to injection attacks."

---

## Bug #3: Weak JWT Secret

### Hint 1 (Subtle)

"What's the default JWT secret being used?"

### Hint 2 (Pointed)

"Check the configuration file for the JWT secret. Is it secure enough for production?"

### Hint 3 (Reveal)

"In `app/core/config.py` line 8, the default JWT secret is 'defaultsecret' which is too weak for production use."

---

## Bug #4: Race Condition in Transfers

### Hint 1 (Subtle)

"Try running multiple transfers concurrently and check the final balances."

### Hint 2 (Pointed)

"The transfer service might have a race condition. Check if the database operations are atomic."

### Hint 3 (Reveal)

"In `app/services/transfer_service.py`, the transfer process uses separate database updates without a transaction. This creates a race condition window."

---

## Bug #5: Memory Leak in Background Tasks

### Hint 1 (Subtle)

"Check what the background task is doing with the data it processes."

### Hint 2 (Pointed)

"Look at the background service - it might be storing data in a way that causes memory growth."

### Hint 3 (Reveal)

"In `app/services/background.py` line 8, there's a global list `invoices = []` that keeps growing without bounds."

---

## Bug #6: Wrong Account ID in Logging

### Hint 1 (Subtle)

"Check the log messages after a transfer to see if they make sense."

### Hint 2 (Pointed)

"The transfer service logs might have incorrect information about which accounts are involved."

### Hint 3 (Reveal)

"In `app/services/transfer_service.py` line 55, the log message has the account IDs swapped."

---

## Bug #7: Off-by-One Pagination Bug

### Hint 1 (Subtle)

"Test the pagination with different page sizes and see if the total pages calculation is correct."

### Hint 2 (Pointed)

"The pagination logic might have an off-by-one error in calculating total pages."

### Hint 3 (Reveal)

"In `app/api/items.py` line 35, the total pages calculation is incorrect due to an off-by-one error."

---

## Bug #8: Wrong SQL Aggregation

### Hint 1 (Subtle)

"Check what the admin metrics are actually counting."

### Hint 2 (Pointed)

"The admin metrics might be counting the wrong fields. Check what the SQL queries are doing."

### Hint 3 (Reveal)

"In `app/api/admin.py` line 20, the transfers metric is counting transfer records instead of transfer amounts."

---

## Bug #9: Missing JWT Expiration

### Hint 1 (Subtle)

"Check if JWT tokens have an expiration time set."

### Hint 2 (Pointed)

"Look at the JWT token creation - it might not be setting an expiration time."

### Hint 3 (Reveal)

"In `app/core/security.py` lines 20-22, the JWT expiration is commented out, so tokens never expire."

---

## Bug #10: Overly Permissive CORS

### Hint 1 (Subtle)

"Check the CORS configuration in the main application file."

### Hint 2 (Pointed)

"The CORS settings might be too permissive for production use."

### Hint 3 (Reveal)

"In `app/main.py` line 15, the CORS configuration allows all origins with `allow_origins=["*"]`."

---

## Bug #11: Incorrect Test Assertion

### Hint 1 (Subtle)

"Look at the failing test more carefully - maybe the test itself is wrong."

### Hint 2 (Pointed)

"Check if the test is asserting the right thing about password storage."

### Hint 3 (Reveal)

"In `tests/test_users.py` line 85, the test assertion is incorrect - it's checking the wrong condition."

---

## Follow-up Interview Questions

After the candidate completes the task, ask these questions:

### Technical Deep-dive

1. "Walk me through how you identified the race condition bug"
2. "What would you do to prevent SQL injection in a production environment?"
3. "How would you monitor this application in production?"

### Problem-solving Approach

1. "What was your debugging strategy?"
2. "How did you prioritize which bugs to fix first?"
3. "What tools did you find most helpful?"

### AI Tool Usage

1. "How did AI tools help you in this process?"
2. "What would you do differently if you couldn't use AI?"
3. "How do you validate AI suggestions?"

### Production Readiness

1. "What additional improvements would you make for production?"
2. "How would you handle this application at scale?"
3. "What monitoring and alerting would you implement?"

### Learning and Growth

1. "What was the most challenging bug to fix?"
2. "What did you learn from this exercise?"
3. "How would you approach debugging in a real production incident?"

## Red Flags to Watch For

- **Security blindness**: Not recognizing security issues
- **No systematic approach**: Randomly trying fixes without understanding
- **Over-reliance on AI**: Copying AI suggestions without understanding
- **Poor documentation**: Not explaining their process
- **No testing**: Not verifying fixes work

## Positive Indicators

- **Systematic approach**: Methodical debugging process
- **Security awareness**: Recognizes and prioritizes security issues
- **Good documentation**: Clear explanation of process and fixes
- **AI tool mastery**: Uses AI effectively while maintaining understanding
- **Production thinking**: Considers real-world implications
