# A6 QA Report

## Summary

3 passed, 2 failed (2 finding(s)), 0 skipped, 0 errored

## Dependency Vulnerabilities — PASS

No findings.

## Static Vulnerabilities — PASS

No findings.

## Hardcoded Secrets — PASS

No findings.

## Dead Code — FAIL

- **low** `api/index.py` — unused function 'password_reset' (60% confidence)

## Functional / Input Validation — FAIL

- **medium** `src/components/Login.jsx` — password input with no visible format validation (pattern/regex/minLength)
