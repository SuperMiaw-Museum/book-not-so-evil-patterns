# Schrödinger's service

**Pattern 008 · Category: software architecture**

**Created: 2026-12-06T11:26:39Z**

**Modified: 2026-12-06T11:51:06Z**

> *“Why stop at quantum when you can superpose even more states?”*

## Problem
Traditional software architectures restrict services to a single state at any given time. This limitation prevents applications from fully embracing the concept of quantum superposition.
## Solution
Represent each possible state using an independent boolean. This allows the service to occupy multiple states simultaneously without requiring quantum hardware.

```python
is_running = True
is_stopped = True
is_starting = True
is_stopping = True
has_error = False
```

Let each observer determine the state of the service by checking the flags relevant to its own responsibilities.
The monitoring system reports that the service is running. The administration interface reports that it is stopped. Both observations are correct.
## Benefits
- Support for state superposition.
- Observer-dependent service status.
- Compatibility with classical hardware.
- Quantum-ready software architecture.
## Success metric
The number of contradictory service states that can coexist without raising an exception.
## The ultimate achievement
The application exhibits quantum behavior without requiring a quantum computer.

At least there is no error.

---

[Book](../README.md) · [Contents](../README.md#contents) · [← Previous](007-the-boolean-crossfire.md) · [Next →](009-cfdd.md)
