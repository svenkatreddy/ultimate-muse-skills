# Health-check your skills

You say:

> What skills do I actually have installed? Anything risky?

What happens:

```bash
python3 skills/skill-manager/scripts/inventory.py ~/workspace/custom-skills
python3 skills/skill-doctor/scripts/health.py ~/workspace/custom-skills
```

The inventory lists every skill: name, size, whether it ships
code, whether its description mentions keys or payment. Usage
comes back unknown when there is no call log. Inventing a number
from file timestamps would be worse than saying so.

The health scan looks for leaked secrets, dangerous
instructions, oversized instruction files and dead links.
Secrets are masked in the report. A security finding fails the
run no matter how tidy everything else is.

A flag is a suggestion for you, never an action the tool takes
alone. Nothing gets deleted by a health check. And a clean scan
does not prove a workspace is safe to share. It catches known
secret shapes, not everything.
