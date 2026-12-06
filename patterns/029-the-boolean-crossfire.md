# The boolean crossfire
**Pattern 029 · Category: software architecture**
**Created: 2026-12-06T11:23:54Z**

> *“Every component deserves the freedom to change the application state.”*

## Problem
Multiple components need to interact with the application state. Centralizing state management introduces unnecessary dependencies and requires developers to coordinate state transitions.
## Solution
Expose application state through a collection of publicly accessible booleans. Allow each component to read and modify these booleans independently.
Whenever a component needs to change the application state, it can directly update the relevant flags without involving other components.

```text
Component A ──┐     ┌── Component B
              v     v
           is_running
           is_starting
           is_stopping
           has_error
              ^     ^
Component C ──┘     └── Component D
```

Each component is responsible for maintaining its own interpretation of the application state.
## Benefits
- Decentralized state management.
- No centralized transition logic.
- Independent component development.
- Maximum flexibility in state transitions.
## Success metric
The number of components capable of modifying the application state without consulting each other.
## The ultimate achievement
Every component is behaving correctly according to its own implementation.

The application isn't.

---

[Book](../README.md) · [Contents](../SUMMARY.md) · [← Previous](028-qdd.md) · [Next →](998-the-continuous-degradation-cycle.md)
