# CFDD

**Pattern 009 · Category: software architecture**

**Created: 2026-12-06T11:31:38Z**

**Modified: 2026-12-06T11:51:06Z**

> *“Why centralize state transitions when your IDE has a search function?”*

## Problem
When application state is managed through independent booleans distributed across multiple components, understanding state transitions becomes increasingly difficult.
## Solution
Introducing **CFDD (Ctrl+F-Driven Development)**, a methodology for navigating distributed state transitions using your IDE's search function.
Use your IDE's search function to locate every occurrence of a state variable.
Manually identify which components read it, which components modify it, and under which conditions.
Repeat this operation for every related boolean until you understand the application state.
To simplify future investigations, document all valid state combinations and the conditions under which transitions between them are allowed.
## Benefits
- No additional architectural abstractions.
- No centralized state management.
- Compatibility with any IDE featuring a search function.
- Improved developer knowledge of the entire codebase.
## Success metric
The number of files a developer needs to inspect before safely changing a boolean.
## The ultimate achievement
You have successfully documented a complete state machine without implementing one.

---

[Book](../README.md) · [Contents](../README.md#contents) · [← Previous](008-schrodingers-service.md) · [Next →](010-the-perfectly-tuned-system.md)
