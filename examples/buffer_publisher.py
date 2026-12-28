"""Optional, standalone Buffer client for reviewed LinkedIn text posts (Python 3.11+)."""
import argparse
import getpass
import json
import os
import sqlite3
import sys
import urllib.request
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

MODES = ("addToQueue", "shareNext", "shareNow", "customScheduled")
ENDPOINT = "https://api.buffer.com"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def api(query, token):
    request = urllib.request.Request(
        ENDPOINT, data=json.dumps({"query": query}).encode(),
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
    )
    with urllib.request.build_opener(NoRedirect).open(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors") or not result.get("data"):
        raise RuntimeError("Buffer did not return a usable result.")
    return result["data"]


def channels(token):
    account = api("query { account { organizations { id } } }", token)["account"]
    for org in account["organizations"]:
        query = ('query { channels(input: {organizationId: ' + json.dumps(org["id"])
                 + '}) { id name service } }')
        for channel in api(query, token)["channels"]:
            if channel["service"] == "linkedin":
                yield channel


def send(payload, token):
    fields = ["text: " + json.dumps(payload["text"]),
              "channelId: " + json.dumps(payload["channel"]),
              "schedulingType: automatic", "mode: " + payload["mode"]]
    if payload["due"]:
        fields.append("dueAt: " + json.dumps(payload["due"]))
    query = ("mutation { createPost(input: {" + ", ".join(fields) + "}) { "
             "__typename ... on PostActionSuccess { post { id } } "
             "... on MutationError { message } } }")
    result = api(query, token)["createPost"]
    if result["__typename"] != "PostActionSuccess" or not result["post"]["id"]:
        raise RuntimeError("No acceptance receipt.")
    return result["post"]["id"]


def validate(payload):
    if not payload["channel"].strip() or not payload["text"].strip():
        raise ValueError("Provide a channel ID and non-empty post.")
    if payload["mode"] not in MODES:
        raise ValueError("Unknown Buffer mode.")
    due = payload["due"]
    if payload["mode"] == "customScheduled":
        if not due:
            raise ValueError("Scheduling needs --due with a timezone.")
        instant = datetime.fromisoformat(due)
        if instant.utcoffset() is None or instant <= datetime.now(timezone.utc):
            raise ValueError("Use a future timestamp with a UTC offset.")
    elif due is not None:
        raise ValueError("Only customScheduled takes --due.")


def open_queue(folder):
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = folder / "queue.sqlite3"
    if folder.is_symlink() or path.is_symlink():
        raise ValueError("Use a private directory and database without symlinks.")
    if os.name == "posix" and (folder.stat().st_mode & 0o077 or
                               (path.exists() and path.stat().st_mode & 0o077)):
        raise ValueError("Queue directory and database must be owner-only.")
    fd = os.open(path, os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0), 0o600)
    os.close(fd)
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY, payload TEXT UNIQUE NOT NULL,
        state TEXT NOT NULL, receipt TEXT)""")
    return db


def draft(db, channel, text, mode, due=None):
    payload = dict(channel=channel, text=text, mode=mode, due=due)
    validate(payload)
    if due:
        instant = datetime.fromisoformat(due).astimezone(timezone.utc)
        payload["due"] = instant.isoformat().replace("+00:00", "Z")
    with db:
        return db.execute("INSERT INTO jobs(payload,state) VALUES (?, 'draft')",
                          (json.dumps(payload, sort_keys=True),)).lastrowid


def read(db, job):
    row = db.execute("SELECT payload,state,receipt FROM jobs WHERE id=?", (job,)).fetchone()
    if not row:
        raise ValueError("Unknown job.")
    return row


def transition(db, job, raw, old, new, receipt=None):
    with db:
        changed = db.execute("""UPDATE jobs SET state=?,receipt=?
            WHERE id=? AND payload=? AND state=?""", (new, receipt, job, raw, old))
        if changed.rowcount != 1:
            raise ValueError("The job changed or has already been processed.")


def dispatch(db, job, reviewed, token):
    payload = json.loads(reviewed)
    validate(payload)
    # Commit the reservation before contacting Buffer. Crashes leave the job on hold.
    transition(db, job, reviewed, "draft", "held")
    receipt = send(payload, token)
    transition(db, job, reviewed, "held", "accepted", receipt)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("channels")
    commands.add_parser("list")
    create = commands.add_parser("draft")
    create.add_argument("--channel", required=True)
    create.add_argument("--file", type=Path, required=True)
    create.add_argument("--mode", choices=MODES, required=True)
    create.add_argument("--due")
    for action in ("show", "dispatch", "cancel", "reconcile"):
        sub = commands.add_parser(action)
        sub.add_argument("job", type=int)
        if action == "reconcile":
            sub.add_argument("--receipt", required=True)
    args = parser.parse_args()
    if args.action in ("channels", "dispatch"):
        if not sys.stdin.isatty():
            raise ValueError("Use an interactive terminal for account actions.")
        token = getpass.getpass("Buffer API key (hidden): ").strip()
        if not token:
            raise ValueError("No key supplied.")
        available = {c["id"]: c["name"] for c in channels(token)}
        if args.action == "channels":
            print(json.dumps(available, indent=2))
            return

    os.umask(0o077)
    directory = Path.home() / ".demir-bot-buffer"
    with closing(open_queue(directory)) as db:
        if args.action == "list":
            for item in db.execute("SELECT id,state FROM jobs ORDER BY id"):
                print(*item)
            return
        if args.action == "draft":
            text = args.file.read_text(encoding="utf-8").rstrip("\r\n")
            print("Draft ID:", draft(db, args.channel, text, args.mode, args.due))
            return
        raw, state, receipt = read(db, args.job)
        payload = json.loads(raw)
        print(json.dumps(dict(id=args.job, state=state, receipt=receipt, **payload), indent=2))
        if args.action == "cancel":
            transition(db, args.job, raw, "draft", "cancelled")
        elif args.action == "reconcile":
            if not args.receipt.strip():
                raise ValueError("Provide the confirmed Buffer post ID.")
            transition(db, args.job, raw, "held", "accepted", args.receipt)
        elif args.action == "dispatch":
            if state != "draft" or payload["channel"] not in available:
                raise ValueError("Expected a draft and an accessible LinkedIn channel.")
            print("LinkedIn destination:", json.dumps(available[payload["channel"]]))
            phrase = f'APPROVE {args.job} {payload["mode"]}'
            if input(f"To submit to Buffer, type {phrase}: ") != phrase:
                print("No post submitted.")
                return
            print("Buffer accepted post:", dispatch(db, args.job, raw, token))


if __name__ == "__main__":
    try:
        main()
    except sqlite3.IntegrityError:
        sys.exit("This exact text, channel and schedule already exist in your queue.")
    except (ValueError, KeyError, OSError, RuntimeError, sqlite3.Error, TypeError, EOFError):
        sys.exit("Action incomplete. Check your inputs and job state with show. "
                 "For held jobs, check Buffer before taking further action.")
