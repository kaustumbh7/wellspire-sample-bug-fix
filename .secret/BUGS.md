# Bug Hunt FastAPI - Complete Bug List

## Overview

This document contains all intentionally planted bugs in the Bug Hunt FastAPI application. Each bug is designed to test specific skills and knowledge areas.

## Bug Categories

### 1. Security Issues (3 bugs)

#### Bug #1: Plaintext Password Storage

- **File**: `app/api/users.py` (line 35)
- **Severity**: Critical
- **Time to Fix**: 5 minutes
- **Root Cause**: Password stored in plaintext instead of hashing
- **Code**: `password=user.password` (should be `password=get_password_hash(user.password)`)
- **Test**: `test_password_hashing` in `tests/test_users.py`
- **Reproduction**: Create user, check database for plaintext password

#### Bug #2: SQL Injection Vulnerability

- **File**: `app/api/items.py` (line 25)
- **Severity**: Critical
- **Time to Fix**: 10 minutes
- **Root Cause**: Raw string formatting in SQL query
- **Code**: `f"SELECT * FROM items WHERE title ILIKE '%{q}%'"`
- **Test**: `test_search_items_sql_injection` in `tests/test_items.py`
- **Reproduction**: Search with `'; DROP TABLE items; --`

#### Bug #3: Weak JWT Secret

- **File**: `app/core/config.py` (line 8)
- **Severity**: High
- **Time to Fix**: 2 minutes
- **Root Cause**: Hardcoded weak default secret
- **Code**: `jwt_secret: str = "defaultsecret"`
- **Test**: Environment variable test
- **Reproduction**: Check environment variables

### 2. Concurrency Issues (2 bugs)

#### Bug #4: Race Condition in Transfers

- **File**: `app/services/transfer_service.py` (lines 25-40)
- **Severity**: Critical
- **Time to Fix**: 15 minutes
- **Root Cause**: Separate DB updates without transaction
- **Code**: Two separate `update()` calls without transaction
- **Test**: `test_concurrent_transfers` in `tests/test_transfers.py`
- **Reproduction**: Run multiple concurrent transfers

#### Bug #5: Memory Leak in Background Tasks

- **File**: `app/services/background.py` (line 8, 45)
- **Severity**: Medium
- **Time to Fix**: 10 minutes
- **Root Cause**: Global list storing invoices indefinitely
- **Code**: `invoices = []` and `invoices.append(...)`
- **Test**: Long-running background task test
- **Reproduction**: Let background task run for extended period

### 3. Logic Errors (3 bugs)

#### Bug #6: Wrong Account ID in Logging

- **File**: `app/services/transfer_service.py` (line 55)
- **Severity**: Low
- **Time to Fix**: 2 minutes
- **Root Cause**: Swapped account IDs in log message
- **Code**: `f"Transfer completed: {amount} from account {to_account_id} to account {from_account_id}"`
- **Test**: Log message verification test
- **Reproduction**: Check log output after transfer

#### Bug #7: Off-by-One Pagination Bug

- **File**: `app/api/items.py` (line 35)
- **Severity**: Medium
- **Time to Fix**: 5 minutes
- **Root Cause**: Incorrect total pages calculation
- **Code**: `total_pages = (total_items + per_page - 1) // per_page`
- **Test**: `test_pagination` in `tests/test_items.py`
- **Reproduction**: Search with pagination

#### Bug #8: Wrong SQL Aggregation

- **File**: `app/api/admin.py` (lines 15-20)
- **Severity**: Medium
- **Time to Fix**: 5 minutes
- **Root Cause**: Counting wrong fields in metrics
- **Code**: `func.count(Transfer.id)` instead of `func.sum(Transfer.amount)`
- **Test**: `test_admin_metrics` in `tests/test_admin.py`
- **Reproduction**: Check admin metrics endpoint

### 4. Infrastructure Issues (2 bugs)

#### Bug #9: Missing JWT Expiration

- **File**: `app/core/security.py` (lines 20-22)
- **Severity**: High
- **Time to Fix**: 5 minutes
- **Root Cause**: JWT tokens never expire
- **Code**: Commented out expiration setting
- **Test**: Token expiration test
- **Reproduction**: Create token, verify no expiration

#### Bug #10: Overly Permissive CORS

- **File**: `app/main.py` (line 15)
- **Severity**: Medium
- **Time to Fix**: 3 minutes
- **Root Cause**: Allow all origins
- **Code**: `allow_origins=["*"]`
- **Test**: CORS configuration test
- **Reproduction**: Check CORS headers

### 5. Test Issues (1 bug)

#### Bug #11: Incorrect Test Assertion

- **File**: `tests/test_users.py` (line 85)
- **Severity**: Low
- **Time to Fix**: 3 minutes
- **Root Cause**: Test expects wrong behavior
- **Code**: `assert stored_password != "testpassword"`
- **Test**: `test_password_hashing`
- **Reproduction**: Run test, see it fails

## Additional Issues

### Performance Issues

- **File**: `app/services/background.py` (line 50)
- **Issue**: `asyncio.sleep(0.1)` causes high CPU usage
- **Fix**: Change to `asyncio.sleep(60.0)`

### Authentication Issues

- **File**: `app/api/auth.py` (line 25)
- **Issue**: Wrong field name in token payload
- **Code**: `payload.get("sub")` should be `payload.get("username")`

## Expected Test Failures

When running `./run_tests.sh`, the following tests should fail:

1. `test_password_hashing` - Password not hashed
2. `test_search_items_sql_injection` - SQL injection vulnerability
3. `test_concurrent_transfers` - Race condition
4. `test_admin_metrics` - Wrong aggregation
5. `test_pagination` - Off-by-one error

## Fixing Priority

1. **Security bugs** (1, 2, 3) - Fix immediately
2. **Concurrency bugs** (4, 5) - Critical for data integrity
3. **Logic bugs** (6, 7, 8) - Affects functionality
4. **Infrastructure bugs** (9, 10) - Security and performance
5. **Test bugs** (11) - Code quality

## Success Metrics

A successful candidate should:

- Find 8-10 out of 11 bugs
- Fix them in correct priority order
- Understand root causes
- Document their process
- Show security awareness
- Use AI tools effectively
