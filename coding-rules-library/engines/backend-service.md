# Backend service best practices

> **Partially specified:** Layering, commands and transaction ownership below are defaults. Complete the remaining TODO sections with the project; they are not validated production policy.
> **Applies to:** REST, GraphQL, and RPC services implemented in any language.

## 1. Core model and project structure

New backend services must separate views -> logic -> models. Default to top-level views/, logic/ and models/ directories with domain submodules as needed. Existing justified layouts may preserve equivalent responsibility boundaries; this does not authorize a framework rewrite.

- Views parse and validate transport input, resolve caller identity, invoke one top-level business command and map its result to a response. They must not access persistence models directly or own business decisions.
- Logic owns business rules, orchestration and transaction boundaries. Organize each business action as a command object with one public `do()` entry point, consistent with frontend business commands. A command may compose other commands; dependencies and inputs are explicit. Keep HTTP request/response objects out of logic.
- Models own persistence mapping and focused data access; they must not coordinate business workflows. Logic may call external clients through explicit dependencies.
- Pure calculations and trivial stateless utilities remain functions. Avoid empty command wrappers or a new class for every database operation. Preserve a justified existing architecture rather than forcing a migration solely to match directory names.

## 2. Request lifecycle

TODO: Define middleware order, propagation of request-scoped context such as trace ID and user ID, and end-to-end timeout and cancellation behavior.

## 3. Persistence

The top-level business command owns the transaction. Nested commands join an explicitly passed unit of work/session and must not commit independently. Do not hold a database transaction across unrelated network I/O; define failure, retry and consistency boundaries for workflows crossing external systems.

TODO: Choose ORM/native SQL, pool configuration, migrations and project-specific concurrency/idempotency guarantees.

## 4. Error handling and logging

TODO: Classify client and server errors, define HTTP status semantics, use structured JSON logs, and connect traces, metrics, and logs.

## 5. Authentication and authorization

TODO: Choose among sessions, JWT, and OAuth. Define route-, resource-, or field-level authorization and CSRF/XSS defenses.

## 6. Performance and observability

TODO: Detect N+1 queries, define local/Redis/CDN cache layers, select APM tooling, and configure slow-query logs.

## 7. Concurrency and rate limiting

TODO: Select token-bucket, leaky-bucket, or sliding-window rate limiting; define idempotency behavior and the boundaries of distributed locks.

## 8. Testing

Test business commands independently of HTTP adapters. Test actual persistence and transaction boundaries through integration checks; replace external clients at explicit boundaries.

TODO: Choose the test database, isolation strategy and transport/contract checks.

## 9. Anti-pattern checklist

TODO: Business logic in controllers, accidental cascade deletion through ORM relationships, N+1 queries, and error messages that leak internal details.

## 10. References

- [The Twelve-Factor App](https://12factor.net/)
- [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines)
- [Google API Design Guide](https://cloud.google.com/apis/design)

New commands use executor-noun class names, such as `RenderJobSubmitter` rather than `SubmitRenderJob`, with one command class per file. Construct inputs and explicit dependencies per invocation; keep intermediate state on that invocation and never share mutable command state between requests. A justified legacy entry-point convention may remain until migration is authorized.
