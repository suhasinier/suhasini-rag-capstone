# Week 3 Activity Notes

## Observation 1

The middleware counts every request path, including `/metrics` itself.

## Observation 2

The `/metrics` response provides both per-endpoint request counts and the total request count, showing which endpoints were used and how many requests the service handled.

## Reflection

If the FastAPI process restarts, all request counts are lost because the counters are stored in an in-memory Python dictionary and are not persisted.

Under heavy concurrency, two simultaneous requests are not guaranteed to increase the counter by two because the counter update is not atomic; simultaneous updates could overwrite one another and cause a lost count.
