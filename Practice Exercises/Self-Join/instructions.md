# The Self-Join

**Module:** 3 — Databases & SQL
**Estimated time:** 25 minutes

## Objective

Query hierarchical (self-referential) data using a self-join. A self-join treats the same table as two separate aliases — one for the "child" rows and one for the "parent" rows — linked by a manager_id foreign key.

## What You'll Do

1. Write a self-join INNER JOIN query to show employee-manager pairs (excluding the CEO who has no manager)
2. Write a LEFT JOIN version that also includes the CEO, showing "top of org" for employees with no manager

## Starter Code

Open `starter.py` — it has guided TODO sections for each task. The employees table with an org-chart hierarchy is provided.

## Deliverable

Two working self-join queries: one INNER JOIN that shows only employees with managers, and one LEFT JOIN that includes the entire org chart.
