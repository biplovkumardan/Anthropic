# 100 Full-Stack Development Engineer Practice Questions and Answers

This is a practice set of general full-stack engineering questions with concise model answers. It is not an official certification question bank. Use the answers as starting points and expand them with examples from your own work.

## Contents

1. [Core Programming and Algorithms (1-18)](#1-core-programming-and-algorithms)
2. [Front-End: HTML, CSS, and JavaScript (19-40)](#2-front-end-html-css-and-javascript)
3. [Back-End and APIs (41-60)](#3-back-end-and-apis)
4. [Databases and Data Management (61-70)](#4-databases-and-data-management)
5. [System Design, APIs, and Security (71-80)](#5-system-design-apis-and-security)
6. [DevOps and Cloud (81-90)](#6-devops-and-cloud)
7. [Testing, Reliability, and Delivery (91-100)](#7-testing-reliability-and-delivery)

## 1. Core Programming and Algorithms

### 1. What is the difference between pass-by-value and pass-by-reference in JavaScript?

**Answer:** JavaScript passes arguments by value. For objects, that value is a reference to the object, so a function can mutate the same object; reassigning the parameter does not reassign the caller's variable.

### 2. What is Big O notation? Give the complexities of binary search, average-case quicksort, and hash-table lookup.

**Answer:** Big O describes how an algorithm's resource use grows with input size. Binary search is O(log n), average-case quicksort is O(n log n), and hash-table lookup is typically O(1) on average, though worst-case lookup can be O(n).

### 3. How would you detect a cycle in a singly linked list?

**Answer:** Use Floyd's tortoise-and-hare algorithm: advance a slow pointer by one node and a fast pointer by two. If they meet, the list contains a cycle; if the fast pointer reaches the end, it does not.

### 4. How would you reverse a string?

**Answer:** Since JavaScript strings are immutable, create a reversed string rather than modifying it in place: `const reversed = [...text].reverse().join("");`. For a mutable character array, swap elements from both ends using two pointers.

### 5. What is the difference between memoization and tabulation in dynamic programming?

**Answer:** Memoization is a top-down approach that uses recursion and caches computed results. Tabulation is a bottom-up approach that iteratively fills a table of results.

### 6. What is a heap, and when would you use one?

**Answer:** A binary heap is a complete binary tree that maintains an ordering rule: a parent is no smaller than its children in a max-heap, or no larger in a min-heap. It is useful for priority queues and for efficiently finding the smallest or largest items.

### 7. Describe in-order, pre-order, and post-order binary-tree traversals.

**Answer:** Pre-order visits root, left, right; in-order visits left, root, right; post-order visits left, right, root. In-order traversal of a binary search tree visits values in sorted order.

### 8. How do you find the lowest common ancestor of two nodes in a binary search tree?

**Answer:** Starting at the root, move left if both target values are smaller than the current value, and right if both are larger. The first node where the targets split—or one target equals the current node—is their lowest common ancestor, assuming both nodes are in the tree.

### 9. What is the difference between a stack and a queue?

**Answer:** A stack is last-in, first-out (LIFO), typically using push and pop. A queue is first-in, first-out (FIFO), typically using enqueue and dequeue.

### 10. What is a hash collision, and how can it be handled?

**Answer:** A collision occurs when different keys map to the same hash-table bucket. Common approaches include chaining entries in each bucket or using open addressing to find another slot.

### 11. Write a SQL query to find the second-highest distinct salary in an `employees` table.

**Answer:**

```sql
SELECT MAX(salary)
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

### 12. What is a deadlock, and how can it be prevented?

**Answer:** A deadlock occurs when tasks wait indefinitely for resources held by one another. A common prevention strategy is to acquire resources in a consistent global order.

### 13. How do REST and GraphQL differ?

**Answer:** REST commonly exposes multiple resource-oriented endpoints with server-defined response shapes. GraphQL exposes a schema through which clients specify the fields they need; it can reduce over-fetching but adds schema and query-management considerations.

### 14. What does idempotence mean for an HTTP method?

**Answer:** An operation is idempotent if repeating the same request has the same intended effect as making it once. `PUT` and `DELETE` are defined as idempotent by HTTP semantics; `POST` is generally not, though an API can add idempotency keys.

### 15. How does CORS work?

**Answer:** CORS is a browser-enforced mechanism for controlling cross-origin access. The server uses response headers such as `Access-Control-Allow-Origin` to declare which origins are permitted; some requests trigger an `OPTIONS` preflight first.

### 16. What is the difference between synchronous and asynchronous programming?

**Answer:** Synchronous code waits for an operation to finish before proceeding. Asynchronous code lets a program make progress while waiting for operations such as network or file I/O, commonly using promises and `async`/`await`.

### 17. What is event bubbling in the DOM?

**Answer:** Event bubbling is the propagation of an event from its target element up through its ancestor elements. A handler can stop that propagation with `stopPropagation()` when appropriate.

### 18. What is a closure in JavaScript?

**Answer:** A closure is a function together with access to variables from its lexical scope, even after the outer function has returned. For example, a function returned by `makeAdder(x)` can still use `x` when later called.

## 2. Front-End: HTML, CSS, and JavaScript

### 19. What is the CSS box model?

**Answer:** An element's box consists of its content, padding, border, and margin. With `box-sizing: border-box`, the declared width and height include the padding and border.

### 20. What is CSS specificity?

**Answer:** Specificity determines which matching CSS declaration takes precedence. In general, ID selectors outrank class, attribute, and pseudo-class selectors, which outrank element selectors; when specificity ties, the later rule wins.

### 21. What does `display: flex` do?

**Answer:** It makes an element a flex container and its children flex items. `justify-content` distributes items along the main axis, while `align-items` aligns them along the cross axis.

### 22. How can you center an item horizontally and vertically using CSS Grid?

**Answer:**

```css
.container {
  display: grid;
  place-items: center;
}
```

### 23. What are ARIA attributes used for?

**Answer:** ARIA attributes communicate accessibility roles, states, and properties to assistive technologies. Prefer semantic HTML elements first, and use ARIA when native semantics are not enough.

### 24. What is the difference between `==` and `===` in JavaScript?

**Answer:** `==` allows type coercion before comparison. `===` compares without coercing types and is generally preferred when that behavior is intended.

### 25. What is a Promise, and how can promises be chained?

**Answer:** A Promise represents the eventual fulfillment or rejection of an asynchronous operation. `.then()` handles fulfillment and can return another value or Promise; `.catch()` handles errors in the chain.

### 26. Write a debounce function in JavaScript.

**Answer:**

```js
function debounce(fn, wait) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), wait);
  };
}
```

### 27. What is event delegation, and why is it useful?

**Answer:** Event delegation attaches a handler to a common ancestor and uses event bubbling to handle events from its descendants. It can reduce the number of listeners and work well for dynamically added elements.

### 28. How do CSS Modules differ from styled-components?

**Answer:** CSS Modules scope class names locally at build time. Styled-components define styles alongside components and typically generate scoped styles at runtime.

### 29. What is the Virtual DOM?

**Answer:** In React, the Virtual DOM is an in-memory representation of the UI. React uses changes between renders to determine updates to the browser DOM; it is an implementation technique, not automatically faster for every workload.

### 30. How does React reconciliation work?

**Answer:** React compares the new rendered element tree with the previous one and applies the updates needed to keep the UI in sync. Stable keys help React track list items across insertions, removals, and reordering.

### 31. What are React Hooks? Name three common Hooks.

**Answer:** Hooks let function components use React features such as state, effects, and context. Common examples are `useState`, `useEffect`, and `useContext`.

### 32. How does the dependency array of `useEffect` work?

**Answer:** React reruns an effect when a value in its dependency array changes. An empty array means the effect has no reactive dependencies; effects may run more than once in development Strict Mode, so they should be safe to repeat and clean up correctly.

### 33. What is code splitting, and how can you use it in React?

**Answer:** Code splitting divides an application into bundles that can be loaded when needed. React supports lazy loading components with `React.lazy` and `Suspense`, often using dynamic `import()`.

### 34. How can you reduce the risk of XSS in a web application?

**Answer:** Escape untrusted content in the correct output context, avoid inserting raw HTML, and sanitize HTML when it must be rendered. A Content Security Policy adds defense in depth but does not replace safe output handling.

### 35. What is Content Security Policy (CSP)?

**Answer:** CSP is a browser security policy that restricts which sources may provide scripts, styles, images, and other resources. A policy can be delivered in an HTTP response header and should be tested before enforcement to avoid breaking the application.

### 36. What is a Service Worker, and what is one use case?

**Answer:** A Service Worker is a background script that can intercept network requests and support features such as offline caching and push notifications. It generally requires a secure context, such as HTTPS, with localhost treated specially for development.

### 37. What is the difference between `localStorage` and `sessionStorage`?

**Answer:** Both store string key-value pairs in the browser. `localStorage` persists across browser sessions until cleared; `sessionStorage` is scoped to a tab's page session and is cleared when that session ends.

### 38. How would you optimize rendering a very large list in React?

**Answer:** Use list virtualization to render only the visible rows, and profile before applying further optimizations. Stable keys and avoiding unnecessary recalculation can also help.

### 39. What is server-side rendering (SSR), and why use it?

**Answer:** SSR generates HTML on the server for a request before sending it to the browser. It can improve initial content availability and search indexing, at the cost of additional server work and hydration complexity.

### 40. What are common Progressive Web App (PWA) features?

**Answer:** PWAs can be installable and may support offline behavior, caching, and app-like navigation. A web app manifest and Service Worker are common building blocks; secure delivery is generally required.

## 3. Back-End and APIs

### 41. What is the Node.js event loop?

**Answer:** The event loop coordinates JavaScript callbacks and asynchronous work in Node.js. JavaScript normally runs on the main thread, while I/O is handled by the operating system or libuv mechanisms, including a thread pool for some operations.

### 42. What is middleware in Express?

**Answer:** Middleware is a function that runs during the request-response cycle and can inspect or modify the request and response, end the response, or pass control onward with `next()`. Error-handling middleware has a distinct signature.

### 43. How should a Node.js service handle an uncaught exception?

**Answer:** Log enough information to diagnose the failure, stop accepting new work, and shut down gracefully so a process manager can restart the service. An `uncaughtException` handler is not a safe way to continue normal operation after an unknown state.

### 44. What is a JSON Web Token (JWT), and what does it contain?

**Answer:** A signed JWT commonly has a header, payload, and signature, encoded as Base64URL segments. Encoding is not encryption, so sensitive data should not be placed in a readable token payload.

### 45. How do SQL and NoSQL databases differ?

**Answer:** Relational databases organize data into tables and commonly support SQL, constraints, and transactions. NoSQL is a broad category that includes document, key-value, and graph databases; data models and consistency guarantees vary by product.

### 46. How do you parameterize a SQL query in Python with psycopg?

**Answer:**

```python
cur.execute("SELECT * FROM users WHERE email = %s", (email,))
```

Parameter binding keeps data separate from SQL syntax and helps prevent SQL injection. Do not build query strings by concatenating untrusted input.

### 47. What is an ORM? Name two ORMs used with Node.js.

**Answer:** An object-relational mapper maps relational database records and operations to programming-language objects. Examples used with Node.js include Sequelize and TypeORM.

### 48. What does the CAP theorem say?

**Answer:** During a network partition, a distributed data system must trade off between consistency and availability for affected operations. The theorem is about behavior during partitions, not a simple choice of any two properties in all circumstances.

### 49. What is an idempotent HTTP method?

**Answer:** An HTTP method is idempotent when multiple identical requests have the same intended effect as one request. `PUT` and `DELETE` are defined as idempotent, although their responses may differ between calls.

### 50. How can you rate-limit an Express API?

**Answer:** Add middleware that limits requests by a chosen key, such as user identity or client IP, over a time window. For multiple server instances, use a shared store and configure trusted proxy handling carefully.

### 51. What is CORS, and how can it be configured in a Node server?

**Answer:** CORS is a browser mechanism that controls whether a web page can read a response from another origin. Configure the server to allow only the required origins, methods, and headers; for example, an Express app can use the `cors` package with a specific origin.

### 52. What is the difference between Dockerfile `COPY` and `ADD`?

**Answer:** `COPY` copies files and directories from the build context into the image. `ADD` has additional behavior, such as extracting local tar archives, so `COPY` is usually clearer when plain copying is all that is needed.

### 53. How would you scale a stateless web service?

**Answer:** Run multiple instances behind a load balancer and use horizontal autoscaling where appropriate. Keep shared state in external systems such as a database or cache rather than in an individual instance's memory.

### 54. What is the circuit breaker pattern?

**Answer:** A circuit breaker stops sending requests to a dependency that is repeatedly failing, allowing it time to recover and preventing some cascading failures. It typically has closed, open, and half-open states.

### 55. Describe the OAuth 2.0 Authorization Code flow.

**Answer:** The client redirects the user to the authorization server; after consent, the server redirects back with an authorization code, which the client exchanges for tokens. Public clients should use PKCE to protect the code exchange.

### 56. What is CSRF, and how can it be mitigated?

**Answer:** Cross-Site Request Forgery tricks a browser into sending an unwanted authenticated request. Defenses can include anti-CSRF tokens, appropriate `SameSite` cookie settings, and checking request origins where suitable.

### 57. How do microservices differ from a monolith?

**Answer:** A monolith is usually built and deployed as one application, while microservices split functionality into separately deployable services. Microservices can enable independent scaling but add network, deployment, and operational complexity.

### 58. How should an application manage environment variables?

**Answer:** Keep configuration and secrets out of source code, and provide them through the deployment environment or a secret manager. A local `.env` file can be convenient for development, but should not be committed.

### 59. What is lazy loading of modules in Python?

**Answer:** Lazy loading delays importing or initializing a module until it is needed, for example by importing inside a function. It can reduce startup work but may make dependencies and errors appear later.

### 60. What are goroutines and channels in Go?

**Answer:** A goroutine is a lightweight concurrent function managed by the Go runtime. A channel is a typed mechanism for goroutines to communicate and synchronize by sending and receiving values.

## 4. Databases and Data Management

### 61. What is a database index, and what are its trade-offs?

**Answer:** An index is a data structure that helps a database find rows without scanning an entire table. It can speed up reads but uses storage and can slow inserts, updates, and deletes because the index must also be maintained.

### 62. What is database normalization?

**Answer:** Normalization structures relational data to reduce duplication and avoid update anomalies. Denormalization may be used deliberately for read performance, but the consistency trade-offs should be understood.

### 63. What is a database transaction?

**Answer:** A transaction groups operations so they are committed or rolled back together. ACID describes common transaction properties: atomicity, consistency, isolation, and durability.

### 64. What are transaction isolation levels?

**Answer:** Isolation levels define how concurrent transactions can observe one another's changes and which anomalies are possible. Higher isolation can prevent more anomalies but may reduce concurrency or require retries.

### 65. What is the difference between an INNER JOIN and a LEFT JOIN?

**Answer:** An `INNER JOIN` returns rows with matching values on both sides. A `LEFT JOIN` returns every row from the left side and matching rows from the right, using `NULL` when there is no match.

### 66. What is a database migration?

**Answer:** A migration is a versioned change to database schema or data, such as adding a column or index. Migrations should be reviewed, tested, and designed with deployment and rollback considerations in mind.

### 67. What is connection pooling?

**Answer:** Connection pooling reuses a bounded set of database connections rather than opening a new connection for every request. Pool size and timeouts should be configured to avoid overwhelming the database or exhausting application resources.

### 68. What is the N+1 query problem?

**Answer:** The N+1 problem occurs when an application makes one query to fetch a set of records and then an additional query for each record's related data. Eager loading, joins, or batching can reduce the number of database round-trips.

### 69. How can you paginate a large query result?

**Answer:** Offset pagination is simple but can become slower and less stable on large, frequently changing datasets. Keyset (cursor) pagination uses an indexed sort key and is often more efficient for sequential navigation.

### 70. What is caching, and what is cache invalidation?

**Answer:** Caching stores frequently used data in a faster layer to reduce latency or load on the source. Cache invalidation is the process of expiring or updating cached values when the source changes, and it must be designed to avoid stale or inconsistent results.

## 5. System Design, APIs, and Security

### 71. What is a load balancer?

**Answer:** A load balancer distributes incoming requests across multiple servers or service instances. It can improve availability and capacity, and may perform health checks before routing traffic.

### 72. What makes an API endpoint well-designed?

**Answer:** A well-designed endpoint has clear resource semantics, consistent request and response formats, appropriate HTTP status codes, and documented validation and error behavior. It should also consider authorization, pagination, and version compatibility.

### 73. How should an API handle errors?

**Answer:** Return an appropriate HTTP status code and a consistent error body that explains the problem without exposing secrets or internal stack traces. Include a request or trace identifier to help correlate the response with server logs.

### 74. How can you make a payment or order-creation API safe to retry?

**Answer:** Accept an idempotency key and persist the outcome associated with that key so a retry does not create a duplicate operation. The key should be scoped to the caller and operation, with a defined retention period.

### 75. What is a message queue, and when would you use one?

**Answer:** A message queue lets producers and consumers exchange work asynchronously. It can smooth traffic spikes and decouple services, but consumers should handle retries, duplicate delivery, ordering needs, and dead-lettered messages.

### 76. What is eventual consistency?

**Answer:** Eventual consistency means replicas may temporarily return different values after an update, but are expected to converge if no further updates occur. Applications should account for the delay when reading recently changed data.

### 77. What is the principle of least privilege?

**Answer:** Give each user, service, and process only the permissions required for its tasks. This limits the damage that can result from mistakes or compromised credentials.

### 78. How should passwords be stored?

**Answer:** Store passwords using a dedicated password-hashing algorithm such as Argon2id, bcrypt, or scrypt, with a unique salt and appropriate work factor. Do not store plaintext passwords or use a fast general-purpose hash such as plain SHA-256.

### 79. What is the difference between authentication and authorization?

**Answer:** Authentication establishes who a user or service is. Authorization determines what that authenticated identity is allowed to do.

### 80. How can an application protect secrets such as API keys?

**Answer:** Store secrets in a managed secret store or protected deployment configuration, restrict access, and rotate them when appropriate. Avoid logging secrets, placing them in client-side code, or committing them to source control.

## 6. DevOps and Cloud

### 81. What is CI/CD?

**Answer:** Continuous Integration (CI) automatically builds and tests changes as they are integrated. Continuous Delivery or Deployment (CD) automates preparing or releasing validated changes to an environment.

### 82. What is the difference between a container and a virtual machine?

**Answer:** Containers isolate applications while sharing the host operating-system kernel. Virtual machines emulate hardware and run separate guest operating systems, so they generally have more overhead but stronger OS-level separation.

### 83. Why use infrastructure as code?

**Answer:** Infrastructure as code defines infrastructure in version-controlled, repeatable configuration rather than manual steps. It supports review and consistency, but changes still need testing and careful access controls.

### 84. What is a health check in a service?

**Answer:** A health check reports whether a service or one of its dependencies is functioning. Liveness checks indicate whether a process should be restarted; readiness checks indicate whether it should receive traffic.

### 85. What is autoscaling?

**Answer:** Autoscaling adjusts the number of service instances based on demand or operational signals. Good policies include limits, startup delays, and metrics that reflect actual capacity needs.

### 86. What is the difference between a rolling deployment and a blue-green deployment?

**Answer:** A rolling deployment gradually replaces old instances with new ones. A blue-green deployment runs two environments and switches traffic from the old version to the new one, enabling a relatively quick traffic rollback if the previous environment remains available.

### 87. What is a CDN, and how can it improve an application?

**Answer:** A Content Delivery Network serves cached content from locations closer to users. It can reduce latency and origin load for cacheable assets, while cache headers and invalidation determine how fresh content remains.

### 88. What is the purpose of centralized logging?

**Answer:** Centralized logging collects logs from multiple services in one searchable system. Structured logs with timestamps, service names, and request identifiers make investigation and correlation easier.

### 89. What is the difference between metrics, logs, and traces?

**Answer:** Metrics are numeric measurements over time, logs are records of individual events, and traces show a request's path across components. Together they help identify and investigate operational issues.

### 90. What is a rollback, and when might you use one?

**Answer:** A rollback restores a previously working application version or configuration after a problematic release. Database changes may not be safely reversible, so deployments should use compatible, staged migrations when possible.

## 7. Testing, Reliability, and Delivery

### 91. What is the difference between unit, integration, and end-to-end testing?

**Answer:** Unit tests check small components in isolation; integration tests check how components work together; end-to-end tests exercise user-visible flows through a larger part of the system. The test mix should balance confidence, speed, and maintenance cost.

### 92. What is mocking in tests, and when should it be used?

**Answer:** A mock replaces a dependency with a controlled test double so a test can isolate behavior or simulate conditions. Use mocks selectively; too many can make tests pass even when real components do not work together.

### 93. What is a flaky test?

**Answer:** A flaky test passes and fails inconsistently without a relevant code change. Common causes include timing assumptions, shared state, nondeterministic data, and dependence on unstable external services.

### 94. How would you test an API endpoint?

**Answer:** Test successful requests, validation failures, authorization cases, relevant boundary conditions, and expected status codes and response bodies. Use integration tests for routing and persistence behavior, and avoid relying only on mocked unit tests.

### 95. What is code coverage, and what does it not tell you?

**Answer:** Code coverage measures which code was executed during tests, such as lines or branches. High coverage does not prove that assertions are meaningful or that important behaviors and failure cases are correct.

### 96. What is a Service Level Objective (SLO)?

**Answer:** An SLO is a target for a service-level indicator over a defined period, such as request success rate or latency. It helps teams make reliability decisions based on user-facing outcomes.

### 97. What is an error budget?

**Answer:** An error budget is the amount of unreliability permitted by an SLO over its measurement window. Teams can use it to balance release speed against reliability work.

### 98. What is graceful degradation?

**Answer:** Graceful degradation means preserving core functionality when a nonessential dependency or feature is unavailable. For example, a service might return cached results while a recommendation component is down.

### 99. How do you approach a production incident?

**Answer:** First assess impact and stabilize the service, then communicate clearly and gather evidence from metrics, logs, and traces. After recovery, document causes and follow-up actions in a blameless review.

### 100. What should a useful code review focus on?

**Answer:** Review correctness, security, maintainability, tests, and whether the change fits the intended design. Keep feedback specific and respectful, and distinguish blocking issues from optional suggestions.
