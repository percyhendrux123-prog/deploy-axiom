<p align="center">
  <a href="https://deployaxiom.com"><img src=".github/deploy-axiom.png" alt="Deploy Axiom™" width="640"></a>
</p>

# deploy-axiom

The Deploy Axiom brand line, made real. One small Python file you can run.

Run it:

```
curl -fsSO https://raw.githubusercontent.com/percyhendrux123-prog/deploy-axiom/main/deploy.py && python3 deploy.py axiom
```

On Windows, use `python` in place of `python3`. Run it in an empty folder: `curl` saves over any `deploy.py` already there.

Python 3.9 or newer. Standard library only: no install step, no network calls, no telemetry. Add `--fast` to skip the pauses.

What it prints:

```
$ deploy axiom

axiom  n.  a rule taken as given, that everything else stands on.

# the axiom every Axiom agent works under
Nothing sends, spends, or spins without the one who holds the gate.

We don't sell automation. We deploy operational agents.
AI agents for client care, follow-up and records, built for your
business and run on your own computer and accounts.
Anything that commits the business waits for your yes.

# who it's for
Independent insurance agencies and sales professionals.

book   https://calendar.app.google/rD42RF3YVLaRV52J6
site   https://deployaxiom.com
```

Tests: `python3 -m unittest`

## Known limits

- The one-line command runs whatever is on `main` at that moment. It checks no signature or hash, so read the file first if that matters to you.
- Colour uses 24-bit ANSI codes whenever the output is a terminal, unless `NO_COLOR` is set or `TERM` is `dumb`. A terminal without 24-bit colour may show it wrong.
- The lines it prints are a statement from Deploy Axiom. Nothing in this file enforces them.

---

Built by [Deploy Axiom™](https://deployaxiom.com). The code is MIT licensed. The Deploy Axiom name and logo are trademarks of Deploy Axiom LLC and are not covered by the licence; see [TRADEMARKS.md](TRADEMARKS.md).
