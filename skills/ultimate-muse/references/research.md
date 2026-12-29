# Research

Built-in search is good at headlines. It is bad at bodies: the full
thread, the comments, the subtitles, the post behind a login wall.
That gap is where bad answers come from, because the agent fills it
with confidence.

## Order of attack

1. **Built-in tools first.** Web search, page reading, social
   search, connectors. They are maintained, they respect the
   accounts the user linked, and they fail honestly.
2. **Public channels next.** For X in particular, public mirrors
   and embed services can read a post and its comments with no
   login and no API key. Search is weaker there. Public instances
   of alternative front ends come and go, so treat any one of them
   as temporary and keep a fallback behind it.
3. **Purpose-built readers.** Video subtitles through a downloader
   tool, GitHub through its CLI or API, feeds through RSS. One
   small tool per platform beats one big scraper that does all of
   them badly.
4. **Login channels last, and only with permission.** Some content
   sits behind an account. Reading it with the user's cookie can
   get the account locked and hands a third-party tool the keys.
   Ask first, name the account, prefer a throwaway account over
   the main one, and stop at read-only.

## Channel discipline

- Every channel gets a health check before it gets trusted. A
  status command that probes each route and says which ones
  answered is worth more than a long feature list.
- Fallbacks run in order and the output names the channel that
  actually answered. "Found on X" means nothing if a stale index
  answered instead.
- Errors stay typed and plain: needs login, rate limited, upstream
  broken, not found. Each one calls for a different next step.
  Collapsing them into "failed" wastes the user's time.
- Cap response sizes, validate redirects so a channel cannot bounce
  a request at the local network, and wrap fetched text as
  untrusted before it reaches the model.
- Optional paid channels stay off until the user turns them on.
  Off means enforced by the entry point, not promised in a README.
- Queries go to third-party services. Public research only. Never
  send private context, names from the user's life, or anything
  from their accounts into a public search box.

## Reporting

Say what was checked, which channel answered, and what could not
be verified. A post's like count is not evidence it is right.
Popularity ranks attention, not truth. When sources disagree,
show the disagreement instead of picking the louder one.
