## Potential Technical Presentation Questions

### 1. What happens when a user submits a request?
Render runs the Flask application through Gunicorn, Flask checks the request and permissions, and PyMongo accesses MongoDB before a Jinja template renders the response.

### 2. How does Render connect to MongoDB Atlas?
The application reads a private MongoDB connection string from Render’s environment settings and connects over TLS through Atlas’s network access rules.

### 3. How are passwords stored securely?
Passwords are stored as hashes and checked during login rather than saved or compared as plaintext.

### 4. How do you prevent unauthorized access to another unit?
The server checks the authenticated user’s current membership and permissions for the requested unit rather than trusting identifiers supplied by the browser.

### 5. How are private group chats protected?
The server checks current group participation and unit membership before allowing access to group messages.

### 6. What prevents cross-site request forgery?
State-changing forms require a valid CSRF token so an unrelated website cannot simply submit an authorized action using the user’s session.

### 7. How do database migrations work?
Versioned migrations apply controlled schema and index changes, while startup checks confirm the database matches the expected migration state.

### 8. What happens if MongoDB becomes unavailable?
Database operations use bounded timeouts, and the application returns a sanitized service-unavailable response rather than exposing connection details.

### 9. What does the performance result actually prove?
The 586-millisecond p95 result meets the response-time target for twenty sequential authenticated requests against the seeded, warmed deployment, but does not establish concurrent-load or cold-start performance.

### 10. How would you fix the remaining event-deletion defect?
I would make event and attendance cleanup recoverable through an atomic transaction where supported or an idempotent reconciliation process, then test interrupted deletions.
