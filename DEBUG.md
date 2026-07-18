# Task 2 - Debug This Code

## Original Code

```python
def process_batch_results(batch_id, raw_counts, results_store={}):
    """
    raw_counts: list of integer channel readings for a sample batch.
    The last value in raw_counts is always the control channel reading.
    Computes the ploidy ratio and stores it in results_store, keyed by batch_id.
    """
    total = sum(raw_counts[:-1])
    baseline = raw_counts[0]

    ratio = total / baseline
    results_store[batch_id] = ratio
    return results_store
```

---

## Corrected Code

```python
def process_batch_results(batch_id, raw_counts, results_store=None):
    if results_store is None:
        results_store = {}

    if len(raw_counts) < 2:
        raise ValueError("raw_counts must contain at least one sample channel and one control channel.")

    total = sum(raw_counts[:-1])

    control = raw_counts[-1]

    if control == 0:
        raise ValueError("Control channel cannot be zero.")

    ratio = total / control

    results_store[batch_id] = ratio

    return results_store
```

---

## Bugs Found

### Bug 1 – Wrong Baseline Used

The original code uses:

```python
baseline = raw_counts[0]
```

However, the problem statement clearly says the **last value** is the control channel.

The correct code is:

```python
control = raw_counts[-1]
```

Using the first channel instead of the control channel produces incorrect ratios, which explains why QA observed values that were two or three times larger than expected.

---

### Bug 2 – Mutable Default Argument

The function defines:

```python
results_store={}
```

Default mutable objects are shared between function calls in Python.

This causes data from previous executions to remain in memory, so a lookup using one `batch_id` can unexpectedly return data from an unrelated earlier batch.

The fix is:

```python
results_store=None
```

and create a new dictionary inside the function.

---

### Bug 3 – Division by Zero

The control channel could be zero.

The original implementation performs division without validation.

The corrected implementation checks for zero and raises a clear exception instead of crashing.

---

### Bug 4 – Missing Input Validation

The original function assumes the list always contains valid values.

The corrected version validates that at least one sample channel and one control channel exist before performing calculations.