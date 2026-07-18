# Task 4 - Code Review

## Issues Identified

### 1. Missing Error Handling

The component does not handle failed API requests. If the server is unavailable or returns an error, users receive no meaningful feedback.

**Recommendation**

- Display loading and error states.
- Show user-friendly error messages.

---

### 2. No Loading State

The UI immediately attempts to render data without indicating that a request is in progress.

**Recommendation**

Display a loading spinner or message while fetching data.

---

### 3. Hardcoded API URL

The API endpoint is hardcoded inside the component.

**Recommendation**

Store the API URL in an environment variable such as:

```
VITE_API_URL=http://127.0.0.1:8000
```

---

### 4. No Separation of Concerns

Fetching logic is mixed with UI rendering.

**Recommendation**

Move API requests into a dedicated service file (for example, `services/api.js`) to improve maintainability and testing.

---

### 5. Missing Pagination

The frontend always loads all batches.

For larger datasets this would negatively impact performance.

**Recommendation**

Implement server-side pagination and request data page by page.

---

### 6. Missing Accessibility Improvements

The table and filter controls could be improved for keyboard and screen-reader users.

**Recommendation**

- Add semantic labels.
- Improve keyboard navigation.
- Use ARIA attributes where appropriate.

---

## Overall Review

The application is functional and easy to understand. Separating API logic, improving accessibility, adding pagination, and using environment variables would improve scalability and maintainability.