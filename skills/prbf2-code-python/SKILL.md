---
name: prbf2-code-python
description: Expert assistant for debugging, drafting, documenting, and consulting on Project Reality BF2's Python 2.7.18 scripts. Use this skill whenever the user mentions working with Project Reality Python code in mods/pr_repo/python, writing game logic handlers, interacting with BF2 server/host APIs, debugging server crashes or logic errors, or following PR coding standards.
---

# prbf2-code-python

Develop, debug, document, and test Python 2.7.18 scripts in Project Reality: Battlefield 2 (`mods/pr_repo/python`).

## When to Use

- Writing or modifying PR:BF2 server/game logic handlers using `host`, `bf2`, or `_realitycore`.
- Debugging crashes, memory hook issues, or logic errors in `mods/pr_repo/python`.
- Refactoring or writing mocked unit tests for PR:BF2 Python modules.

## Directory

- [The PEP-8 style guide](references/pep8-style-guide.md): Load when formatting code, grouping imports, or checking line limits and comparisons.
- [The PR Python coding standards](references/coding-standards.md): Load for repository naming idioms, module aliases, and code rules.
- [The common architectural patterns guide](references/common-patterns.md): Load when drafting new feature handlers, event callbacks, or timers.
- [The debugging and memory safety playbook](references/debugging-playbook.md): Load when diagnosing crashes, server hooks, or Windows/Linux differences.
- [The unit testing and mocking guide](references/testing-guide.md): Load when writing tests or mocking `host` and `bf2` engine modules.

## Environment Constraints

- **Python version**: Python 2.7.18 only. Use Python 2.7 syntax and semantics (old-style division unless `from __future__ import division` is present, `xrange` for large loops).
- **Engine context**: Runs inside the BF2 dedicated/listen server interpreter (`host`, `bf2`, and native extensions like `_realitycore`).
- **Platform parity**: Guard platform-specific memory hooks or vtable logic with `rmemory.isWindowsListenServer`.

## Code Style

- **No code golfing**: Avoid compressed one-liners, nested comprehensions, chained ternaries, or single-line `if`/`for` statements.
- **Indentation**: Use 4 spaces per indentation level (never tabs). Break long expressions cleanly with parentheses.
- **Naming**: Use descriptive variable names (`targetPlayer`, `vehiclePosition`, `distanceSquared`, `remainingSupplyCount`), not single-letter names or cryptic abbreviations (`p`, `v`, `tmp`).
- **PR conventions**: `PascalCase` for classes, `camelCase` for functions/methods, `g_` prefix for globals (`g_maxPlayers`, `g_supply_objects`), and `UPPER_SNAKE_CASE` for module-level constants.
- **Module aliases**: Use the standard `r` prefix aliases:

```python
import realityadmin as radmin
import realityconstants as rconstants
import realitycore as rcore
import realitydebug as rdebug
import realityevents as revents
import realitymemory as rmemory
import realityserver as rserver
import realityspawner as rspawner
import realitytimer as rtimer
import realityvehicles as rvehicles
import realityzones as rzones
```

## Core Patterns

- **Namespace handlers**: Structure feature handlers as classes with `@classmethod` methods (`init`, `refresh`, `send`, `stop`):

```python
class FeatureHandler:
    trackedPlayers = set()

    @classmethod
    def init(cls):
        if rmemory.isWindowsListenServer:
            return

        rtimer.repeatingTask(cls.refresh, 1.0)
        host.registerHandler('PlayerConnect', cls.playerConnect, 1)

    @classmethod
    def playerConnect(cls, connectingPlayer):
        cls.trackedPlayers.add(connectingPlayer)

    @classmethod
    def refresh(cls, args=None):
        for activePlayer in bf2.playerManager.getPlayers():
            if activePlayer not in cls.trackedPlayers:
                continue
            # Handler logic here
```

- **Events**: Register callbacks with `host.registerHandler('EventName', callback, priority)`.
- **Timers**: Use `rtimer.repeatingTask(callback, intervalSeconds)` for periodic polling and `rtimer.callLater(delaySeconds, callback, *args)` for delayed calls.
- **Logging**: Use `rdebug.debugMessage(message, category)` for runtime diagnostics.

## Validation

1. Confirm Python 2.7.18 compatibility (no f-strings, type annotations, walrus operator, or Python 3-only stdlib calls).
2. Verify 4-space indentation, 79-character line limits, and `is None` / `is not None` comparisons per [the PEP-8 style guide](references/pep8-style-guide.md).
3. Check platform guards around memory hooks using [the debugging and memory safety playbook](references/debugging-playbook.md).

## Gotchas

- Code generated with Python 3 syntax (such as f-strings or `print()` keyword arguments like `flush=True`) will fail inside the BF2 Python 2.7.18 runtime.
- Windows listen servers and Linux dedicated servers differ in memory layout and vtable hooks; check `rmemory.isWindowsListenServer` before calling low-level hooks.
