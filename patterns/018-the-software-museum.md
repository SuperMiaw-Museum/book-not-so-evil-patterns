# The software museum

**Pattern 018 · Category: software architecture**

**Created: 2026-10-26T10:11:31Z**

**Modified: 2026-12-06T11:48:05Z**

> *“Good software solves problems. Great software demonstrates design patterns.”*

## Problem

Your application works perfectly, but its architecture is disappointingly simple. A few functions, some straightforward logic, and barely any abstractions. How can anyone appreciate the engineering effort behind such a primitive design?

## Solution

Start by introducing a Factory to create your objects. Add a Strategy to select their behavior, an Observer to monitor their state, and a Decorator to extend their functionality.

Soon, every operation passes through several layers of abstraction. Introduce a Mediator to coordinate them, an Adapter to connect them, and a Facade to hide the resulting complexity.

As the architecture evolves, developers stop discussing what the application does and start discussing which patterns it demonstrates. Code reviews become guided tours, and documentation proudly describes every architectural masterpiece.

Eventually, someone suggests replacing the entire system with a simple function. The proposal is immediately rejected as architectural vandalism.

## Benefits

- Every design pattern has a place to shine.
- New developers receive a comprehensive education in software architecture.
- Refactoring becomes an exercise in historical preservation.
- The original business requirements are no longer a distraction.

## Success metric

More design patterns than functional requirements.

## The ultimate achievement

The application no longer serves a purpose. Fortunately, it is now open to visitors.

---

[Book](../README.md) · [Contents](../README.md#contents) · [← Previous](017-the-perfectly-shareable-project.md) · [Next →](019-the-perfectly-managed-software-afterlife.md)
