# The boolean garland

**Pattern 006 · Category: software architecture**

**Created: 2026-12-06T11:05:49Z**

**Modified: 2026-12-06T11:51:06Z**

> *“Why use a state machine when you can combine booleans for Christmas?”*

## Problem
State machines require developers to explicitly define states and transitions. Adding a new state may require reconsidering the entire model.

## Solution
Replace the state machine with independent boolean flags. Whenever a new state is needed, introduce another boolean and combine it with the existing ones.

```python
# pylint: disable=all

                          if (
                       is_enabled
                     and is_running
                   and (not is_paused
                 or is_resuming or is_idle)
               and (is_ready or is_starting)
             and (is_online or is_connecting)
           and (not has_error or is_recovering)
         and (is_synced or is_syncing or is_dirty)
       and (not is_locked or is_unlocked or is_admin)
     and (not is_stopping or is_forced or is_restarting)
   and (is_initialized or is_initializing or is_restoring)
 and (not is_busy or is_waiting or is_pending or is_retrying)
and (is_available or is_degraded or is_offline or is_emergency)
                          ):
                          run()
```

## Benefits
- No explicit state machine to maintain.
- New states can be introduced with a single boolean.
- Existing states can be combined without prior planning.
- Seasonal decoration included.
- It passes all Pylint checks.

## Success metric
Thirty-one independent booleans provide 2,147,483,648 possible states without having to implement them individually.

## The ultimate achievement
The application supports more states than its developers can enumerate. The Christmas tree stays up all year.

---

[Book](../README.md) · [Contents](../README.md#contents) · [← Previous](005-the-surprise-trigger.md) · [Next →](007-the-boolean-crossfire.md)
