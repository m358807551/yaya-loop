# Web frontend best practices

> **Partially specified:** Business-command boundaries below are defaults. Complete remaining TODO sections for the project before treating them as production policy.
> **Applies to:** React 18+, Vue 3, and Svelte 4+. Add framework-specific sections when needed.

## 1. Core model and project structure

Default to thin UI adapters over business logic for coordinated user actions. Pages and components render state, collect input and invoke business operations. Multi-step actions such as checkout, form submission with business validation, or bulk editing should use a command object with explicit dependencies and a public `do()` entry point consistent with backend business commands. Keep the business command independent of component instances and DOM APIs; API clients and state adapters sit behind explicit boundaries.

Use commands where they clarify sequencing, failure handling and testability. Local open/close state, input binding, rendering, selectors and pure calculations remain idiomatic components, hooks/composables, stores or functions. Do not wrap every click in a class or import the backend persistence layer into the browser. Server rules and authorization remain authoritative on the server.

Create per-invocation command state for concurrent actions; do not share mutable intermediate state across requests. UI adapters own lifecycle cleanup, cancellation and stale-result handling; commands accept explicit cancellation/dependency inputs when needed. Avoid copying server state into a second competing store.

Preserve an established framework architecture when replacement would add complexity; document the boundary rather than force a class migration. TODO: Choose feature-first layout and project-specific pages, components, hooks and store conventions.

## 2. Rendering lifecycle

TODO: Cover mount, update, and unmount hooks such as `useEffect`, `onMounted`, and `onMount`; clean up side effects; and define when memoization is justified.

## 3. State management

TODO: Define selection criteria for local state, context, and global stores such as Zustand, Pinia, and Svelte stores. Isolate server state through TanStack Query or SWR.

## 4. Events and cross-component communication

TODO: Define props-down/events-up communication, when an event bus or pub-sub is justified, and why excessive `forwardRef` plus `useImperativeHandle` should be avoided.

## 5. Styling conventions

TODO: Choose among CSS Modules, Tailwind, styled-components, and vanilla-extract, and define where design tokens live.

## 6. Performance traps

TODO: Cover unnecessary rerenders, incorrect `useEffect` dependencies, unstable list keys, and image and font loading strategies.

## 7. Accessibility and SEO

TODO: Define semantic HTML, appropriate ARIA usage, and how SSR, SSG, or ISR choices affect SEO.

## 8. Testing

Test business commands without mounting a component; cover failure, cancellation and overlapping actions where relevant. Use component/integration checks for UI wiring and lifecycle behavior.

TODO: Choose unit, component and end-to-end tools and project boundaries.

## 9. Anti-pattern checklist

TODO: Pervasive `any`, uncancelled fetches inside `useEffect`, props drilling beyond three levels, and global CSS pollution.

## 10. References

- [React documentation](https://react.dev)
- [Vue style guide](https://vuejs.org/style-guide/)
- [Svelte tutorial](https://svelte.dev/tutorial)

New business commands use executor-noun names such as `RenderJobSubmitter` rather than `SubmitRenderJob`, with one command class per file, constructor inputs and explicit dependencies. A justified legacy entry-point convention may remain until migration is authorized.
