# Task 4 – Code Review

## Code Review

The following issues should be addressed before this pull request is approved.

---

## 1. Critical – Hardcoded API Key

```python
API_KEY = "sk_live_xxxxxxxxxxxxxxxxxxxxxxxxx"
```

### Problem

A production API key is committed directly into source code.

### Risks

- Credential exposure
- Unauthorized access
- Difficult key rotation
- Violates security best practices

### Recommendation

Store secrets in environment variables or a secure secrets manager.

Example:

```python
import os

API_KEY = os.getenv("API_KEY")
```

---

## 2. Critical – SQL Injection

```python
batch = db.execute(f"SELECT * FROM batches WHERE id = {batch_id}")
```

### Problem

The SQL query is constructed using string interpolation.

An attacker could manipulate `batch_id` to execute arbitrary SQL.

### Recommendation

Use parameterized queries.

Example:

```python
batch = db.execute(
    "SELECT * FROM batches WHERE id = ?",
    (batch_id,)
)
```

---

## 3. Critical – Server-Side Request Forgery (SSRF)

```python
partner_url = batch["partner_webhook"]

requests.post(partner_url, ...)
```

### Problem

The application sends requests to a URL stored in the database without validation.

If an attacker controls this value, they could force the server to make requests to internal services or malicious endpoints.

### Recommendation

- Validate webhook URLs.
- Allow only approved domains.
- Use an allowlist.

---

## 4. High – Missing Error Handling

```python
requests.post(...)
```

### Problem

Network failures, timeouts, or HTTP errors are ignored.

The endpoint always returns:

```json
{"sent": true}
```

even if the notification failed.

### Recommendation

- Add timeout values.
- Catch exceptions.
- Check HTTP status codes.
- Return an appropriate error response.

---

## 5. High – No Authentication or Authorization

The endpoint allows notifications without verifying whether the caller is authorized.

### Recommendation

Require authentication and verify permissions before sending partner notifications.

---

## 6. Medium – Batch Existence Not Checked

The code assumes the batch exists.

If no record is found:

```python
partner_url = batch["partner_webhook"]
```

will fail.

### Recommendation

Return **404 Not Found** when the batch does not exist.

---

## 7. Medium – No Response Validation

The response from the partner webhook is ignored.

A failed request (HTTP 500, 404, etc.) is treated as successful.

### Recommendation

Validate the response and log failures.

---

## 8. Medium – Missing Request Timeout

The request has no timeout.

A slow or unavailable webhook could block the application.

### Recommendation

Use:

```python
requests.post(..., timeout=10)
```

---

## 9. Medium – No Logging

Failures and successful notifications are not logged.

### Recommendation

Log:

- Batch ID
- Partner URL
- Response status
- Errors

This improves troubleshooting and auditing.

---

## 10. Low – Poor API Response

The endpoint always returns:

```json
{
  "sent": true
}
```

This provides very little information.

### Recommendation

Return meaningful status information, for example:

```json
{
  "batch_id": 101,
  "partner": "LabCorp",
  "status": "Notification sent",
  "http_status": 200
}
```

---

# Overall Review

I would **not approve** this pull request in its current state.

The hardcoded production API key, SQL injection vulnerability, and potential SSRF issue are critical security risks and should be resolved before merging. Additional improvements include proper authentication, input validation, error handling, timeout configuration, response validation, and logging to make the endpoint secure and reliable.