#!/usr/bin/env python3
"""deploy.py: the Deploy Axiom brand line, made real.

    python deploy.py axiom          run it
    python deploy.py axiom --fast   same output, no pauses

Standard library only. No network calls, no install step, no telemetry.
"""
import os
import sys
import time

LINES = [
    ("cmd", "$ deploy axiom"),
    ("", ""),
    ("text", "axiom  n.  a rule taken as given, that everything else stands on."),
    ("", ""),
    ("note", "# the axiom every Axiom agent works under"),
    ("text", "Nothing sends, spends, or spins without the one who holds the gate."),
    ("", ""),
    ("text", "We don't sell automation. We deploy operational agents."),
    ("text", "AI agents for client care, follow-up and records, built for your"),
    ("text", "business and run on your own computer and accounts."),
    ("text", "Anything that commits the business waits for your yes."),
    ("", ""),
    ("note", "# who it's for"),
    ("text", "Independent insurance agencies and sales professionals."),
    ("", ""),
    ("link", "book   https://calendar.app.google/rD42RF3YVLaRV52J6"),
    ("link", "site   https://deployaxiom.com"),
]

USAGE = "usage: python deploy.py axiom [--fast]"

# Brand colors: ink ground, stone text, muted prompt and notes.
INK = (18, 19, 22)
STONE = (241, 237, 228)
MUTED = (140, 138, 132)
WIDTH = 72


def _color_ok(stream):
    return stream.isatty() and os.environ.get("NO_COLOR") is None and os.environ.get("TERM") != "dumb"


def _paint(text, fg, color):
    if not color:
        return text
    pad = " " * max(0, WIDTH - len(text))
    return "\033[48;2;%d;%d;%dm\033[38;2;%d;%d;%dm  %s%s  \033[0m" % (INK + fg + (text, pad))


def deploy(fast=False, out=sys.stdout):
    color = _color_ok(out)
    if color:
        out.write(_paint("", STONE, True) + "\n")
    for kind, text in LINES:
        fg = MUTED if kind in ("note",) else STONE
        if kind == "cmd" and color:
            line = "\033[48;2;%d;%d;%dm  \033[38;2;%d;%d;%dm$\033[38;2;%d;%d;%dm%s%s  \033[0m" % (
                INK + MUTED + STONE + (text[1:], " " * max(0, WIDTH - len(text))))
        else:
            line = _paint(text, fg, color)
        out.write(line + "\n")
        out.flush()
        if not fast and kind in ("cmd", "text", "note"):
            time.sleep(0.35 if kind != "cmd" else 0.8)
    if color:
        out.write(_paint("", STONE, True) + "\n")
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    fast = "--fast" in args
    words = [a for a in args if a != "--fast"]
    if not words:
        print(USAGE)
        return 2
    if words != ["axiom"]:
        print("Only axiom deploys here.")
        print(USAGE)
        return 2
    return deploy(fast=fast)


def cli():
    try:
        code = main()
        sys.stdout.flush()  # here, where a closed pipe is handled, not at interpreter exit
        return code
    except KeyboardInterrupt:
        return 130
    except BrokenPipeError:
        # The reader went away (for example `| head`). Keep the exit flush from failing too.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 1


if __name__ == "__main__":
    sys.exit(cli())
