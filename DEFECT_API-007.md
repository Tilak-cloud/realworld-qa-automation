# API-007 — Invalid bearer token returns HTTP 500 instead of 401

**Area:** Authentication — `GET /api/user`
**Severity:** Medium (authentication error handling)
**Type:** API defect

## Expected result
A request to `GET /api/user` with an invalid bearer token should return **401 Unauthorized**.

**Environment:** Local Django Ninja backend — `http://127.0.0.1:8000`
**Endpoint:** `GET /api/user`
**Authentication:** Bearer token

## Actual result
The API returns **500 Internal Server Error** for an invalid bearer token. The malformed-token scenario (`Bearer abc`) is also covered by the automated suite and is expected to return 401, but currently returns 500.

## Reproduction
1. Start the Django Ninja backend.
2. Send `GET http://127.0.0.1:8000/api/user`.
3. Add the header `Authorization: Bearer invalid_token_123`.
4. Observe the response status.
5. Repeat with `Authorization: Bearer abc` to exercise the malformed-token case.

## Automated coverage
- `test_get_current_user_invalid_token`
- `test_get_current_user_malformed_token`

Both tests assert the expected status code 401. A failure showing actual status 500 is evidence of the backend defect, not a reason to change the test expectation.

### Test execution evidence

During the latest local and CI test runs, both invalid-token scenarios
returned HTTP 500 instead of the expected HTTP 401.

The tests remain unchanged and continue to assert HTTP 401.

## Impact
Clients receive a server-error response for an authentication failure. This exposes an incorrect error-handling path and makes invalid credentials appear to be an internal server failure.

## Status
Open — requires a backend fix.

The defect can be considered resolved when:
- Invalid bearer tokens return HTTP 401.
- Malformed bearer tokens return HTTP 401.
- The corresponding automated tests pass without changing their expected status codes.

## CI handling

The two automated tests covering this defect are marked with
`pytest.mark.xfail(strict=True)`.

This allows CI to report the known backend behavior as an expected
failure (XFAIL) rather than an unexpected test failure.

The tests continue to assert the correct expected HTTP status code: 401.

With `strict=True`, if the backend is fixed and either test passes,
pytest reports XPASS as a failure. This ensures the defect classification
is reviewed and removed when the backend behavior is corrected.