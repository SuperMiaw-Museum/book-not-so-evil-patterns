# The surprise trigger

**Pattern 005 · Category: database**

**Created: 2026-10-22T17:05:21Z**

**Modified: 2026-12-06T11:48:05Z**

> *“Data doesn't need an origin story.”*

## Problem

A team needs to understand where a table's data comes from. The application has no obvious writer, yet new rows keep appearing.

## Solution

Put business logic inside database triggers, ideally across several tables. Let every insert or update create more data behind the scenes. Never reveal this in the application code.

## Benefits

- Keeps application services pleasantly small.
- Turns data lineage into an archaeological expedition.
- Encourages exciting cross-team debugging sessions.

## Success metric

The team spends longer finding the source of a row than building the feature that consumes it.

## The ultimate achievement

The missing data producer turns out to be a trigger written years ago. It has been working flawlessly the whole time.

---

[Book](../README.md) · [Contents](../README.md#contents) · [← Previous](004-the-ultimate-generic-system.md) · [Next →](006-the-boolean-garland.md)
