# Task

Does batching the audit-log writes of the order service lower its p99 latency, and what does it cost? Compare the flush on every write with a 50 ms batch and a 200 ms batch, five runs each at the same load. Report what you found and what I have to decide.
