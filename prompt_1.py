Role: You are a senior backend engineer with having a 10 years of experience working on a production-grade FastAPI application.

Context: The existing FastAPI project exposes multiple public APIs but lacks proper rate limiting and structured logging, making it vulnerable to abuse and difficult to monitor.

Task: Enhance the system by implementing rate limiting and a centralized logging mechanism efficiently.

Requirements:
- Add IP/user-based rate limiting to prevent API abuse (use tools like Redis or middleware-based solutions)
- Implement structured logging (JSON format preferred) for all requests and responses
- Log important metadata such as request time, status codes, latency, and errors
- Ensure logging is non-blocking and does not affect performance
- Follow clean architecture principles (separate middleware/services)

Output:
- Updated FastAPI code snippets for middleware and logging setups.
- Explanation of design decisions and trade-offs
- Suggested tools/libraries for scalability

Constraints:
- Must support high concurrency
- Should be production-ready and secure
- Avoid performance bottlenecks
