# Why does a saved zero turn into 10?

A settings screen lets people choose how many recent items to display. Choosing zero hides the list. If the setting is missing, the app should show ten items.

## Request

> I saved 0, but when I reopened settings the screen showed 10. The loader passed 0 to `display_amount`. Explain what happened and show the smallest fix that preserves the function’s arguments.

## What went wrong

The [original function](start.py) uses `return amount or fallback`. Python treats both `0` and `None` as false, so either value selects the fallback. The saved value survives loading and gets replaced when the screen decides what to display.

## Proposed fix

Check for the one value that means the setting is missing.

```python
def display_amount(amount, fallback=10):
    return fallback if amount is None else amount
```

| Call | Original result | Expected after the change |
| --- | --- | --- |
| `display_amount(0)` | 10 | 0 |
| `display_amount(None)` | 10 | 10 |
| `display_amount(4)` | 4 | 4 |
| `display_amount(0, fallback=5)` | 5 | 0 |
| `display_amount(None, fallback=5)` | 5 | 5 |

The table traces the two expressions by hand. The last two calls show why the function still needs to respect the caller’s choice of fallback.
