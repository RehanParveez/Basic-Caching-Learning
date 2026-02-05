# Django Cache Demo

## Why this small project is about?

This project is mainly to like **understand the Django caching concept properly**, and it has code example alongside the theory for understanding.
So this is just the start to like before moving to the Redis and Celery concepts, this small projects shows like **how the Django cache works on its own**, how the cache keys behave or act, further when the cache expires, and also how the different caching ways are there to feel code in.

So this is a small demo project which is simply focused only on the **learning and experimenting** with the Django cache.

=====

## What it teaches?

- What caching really means in Django?
- How the `cache.get()` and `cache.set()` work in real views
- What is the difference between the manual caching and the decorator-based caching
- How the caching helps avoid the repeated computation
- How the cache expiry (timeout) happens on using

=====

## Concepts used in this project

### 1. Low-level cache (using the manual get/set)

This is the most basic and the important one.

Here we manually check like:
- if the data exists in the cache using `cache.get(key)`
- and if it exists then -> return it
- and if it doesn’t exist then -> calculate the value of it and store it using the `cache.set(key, value, timeout)`

this helps in understanding:
- What a **cache hit** is?
- What a **cache miss** is?
- How the timeout controls the cache expiry?

so this is very useful for the APIs where you want the **full control** like over what is cached and when it should be invalidated.

=====

### 2. View-level cache (using decorator)

Then after the low-level caching, here we try the Django’s built-in decorator:

`@cache_page(seconds)`

Here:
- this doen't uses any manual get/set logic
- rather here Django automatically cached the **entire response**
- and then the same response was returned until cache expired

So this shows:
- what decorator caching is **very simple**
- and its very useful for the simple read-only endpoints usage and understanding

=====

### 3. Caching multiple values (like showing lists)

In this part, we show like caching something like a **product list**.
means instead of a single value, we cached a list here.

This shows like how:
- the Cache can store the lists and the dictionaries
- also it shows how Cache is not limited to strings only
- and also this pattern is very similar looking to caching the database query results

So these are some commonly used ways in which the caching works in the real projects.

