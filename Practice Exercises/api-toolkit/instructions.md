# Build Your API Testing Toolkit

**Module:** 4 — REST API Fundamentals
**Estimated time:** 40 minutes

## Objective

Build a reusable API client class following the base class + subclass pattern.

## Before You Start

Read [Consuming & Testing APIs — Concept](../../course-content/Consuming%20%26%20Testing%20APIs%20%E2%80%94%20Concept.md) and follow [Consuming & Testing APIs — Guided Example](../../course-content/Consuming%20%26%20Testing%20APIs%20%E2%80%94%20Guided%20Example.md) first. The example explains `requests.Session`, URL joining, query parameters, JSON responses, and `raise_for_status()`.

## What You'll Do

1. Implement an `APIClient` base class with `get()`, `post()`, `patch()`, and `delete()` methods that use `requests.Session()` for connection reuse.
2. Create a `JSONPlaceholderClient` subclass with domain-specific methods: `get_user()`, `get_user_posts()`, `create_post()`, and `search_posts()`.
3. Write a demo in `__main__` that fetches a user profile, lists their posts, creates a new post, and searches posts by keyword.

## Starter Code

Open `starter.py` and complete its TODO sections in order: implement the base client, implement the JSONPlaceholder methods, then finish the demo. Use `curl_practice.txt` to run and record the four terminal requests. JSONPlaceholder simulates POST responses; created posts are not persisted.

## Deliverable

Completed `starter.py` (a reusable API client module with a demo that exercises all client methods) and completed `curl_practice.txt`.
