# Skill health

An agent workspace is code now. Rule files, memory, a folder of
skills. It deserves the same checks as any codebase, and it
rarely gets them.

Two small scripts in this repo do the mechanical part:

- `scripts/inventory.py` lists what is installed: name, size,
  whether it ships code, whether its description mentions keys or
  payment. Read-only. Usage frequency comes back unknown when
  there is no call log, because inventing a number from file
  timestamps would be worse than saying so.
- `scripts/health.py` scans for leaked secrets, dangerous
  instructions, oversized instruction files and dead relative
  links. Secrets are masked in the report. A security finding
  fails the run no matter how tidy everything else is.

## Reading the results

- A flag is a suggestion for a human, never an action the tool
  takes alone. Nothing gets deleted by a health check.
- Overlap candidates need judgment. Three video skills can sound
  alike and do different jobs. The tool lists them side by side;
  a person decides.
- Categories from keywords are rough. Use them as a map of where
  the weight sits, not as analysis.
- Context size is a real cost. A skill with tens of kilobytes of
  instructions taxes every task it triggers on. Big is not bad,
  but big and vague is.

## Honest limits

Pattern scanning catches known secret shapes, not everything. A
clean scan does not prove a workspace is safe to share. Anything
that ever sat in a shared folder should be treated as exposed
and rotated, scan or no scan.

Run the check before sharing a workspace, after installing
anything new, and when the agent starts behaving like it has too
many opinions. "What is running on this machine" should be a
query, not a memory test.
