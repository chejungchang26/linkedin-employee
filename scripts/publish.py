#!/usr/bin/env python3
"""Publish one approved text post through LinkedIn's official API.

Run by a person in their own terminal. It shows the exact text, asks them to type PUBLISH, then asks
for their access token, which is never stored. Exit codes: 0 = published, 1 = not published or
unknown, 2 = bad usage. With --test it only reads the account name and publishes nothing.
"""
import getpass
import json
import pathlib
import sys
import urllib.error
import urllib.request

from check_text import check

API = "https://api.linkedin.com"


def request(url, token, body=None):
    headers = {"Authorization": f"Bearer {token}", "X-Restli-Protocol-Version": "2.0.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(body).encode()
    return urllib.request.urlopen(urllib.request.Request(url, body, headers), timeout=30)


def publish(text, token, api=API):
    """Post the text publicly as the token's owner and return the post's id."""
    with request(f"{api}/v2/userinfo", token) as response:
        person = json.load(response)["sub"]
    share = {"shareCommentary": {"text": text}, "shareMediaCategory": "NONE"}
    with request(f"{api}/v2/ugcPosts", token, {
        "author": f"urn:li:person:{person}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": share},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }) as response:
        return response.headers.get("X-RestLi-Id", "")


def read_only_test(api):
    token = getpass.getpass("Read-only test. LinkedIn access token (hidden, not stored): ").strip()
    if not token:
        print("Cancelled. Nothing was sent.")
        return 1
    try:
        with request(f"{api}/v2/userinfo", token) as response:
            user = json.load(response)
        user["sub"]
    except urllib.error.HTTPError as error:
        print(f"LinkedIn refused the token ({error.code}). Nothing was published.", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError) as error:
        print(f"Test failed ({error}). Nothing was published.", file=sys.stderr)
        return 1
    print(f"Token works for: {user.get('name', 'unnamed account')}. Nothing was published.")
    print("This does not test permission to post (w_member_social).")
    return 0


def main(args, api=API):
    if len(args) != 1:
        print("usage: publish.py DRAFT_FILE | --test", file=sys.stderr)
        return 2
    if not sys.stdin.isatty():
        print("Not published: a person must run this in their own terminal.", file=sys.stderr)
        return 1
    if args[0] == "--test":
        return read_only_test(api)
    path = pathlib.Path(args[0])
    try:
        text = path.read_text(encoding="utf-8-sig").strip()
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read draft: {error}", file=sys.stderr)
        return 2
    done = path.parent.parent / "published" / path.name
    if done.exists():
        print(f"Not published: {done} exists, so this draft may already be live.", file=sys.stderr)
        return 1
    size, errors, warnings = check("post", text)
    print(f"----- PUBLIC POST, {size} characters -----\n{text}\n-----")
    for item in errors + warnings:
        print(f"CHECK: {item}")
    if errors:
        print("Not published: fix the errors first.", file=sys.stderr)
        return 1
    if input("Type PUBLISH to post this publicly, or press Enter to cancel: ").strip() != "PUBLISH":
        print("Cancelled. Nothing was sent.")
        return 1
    token = getpass.getpass("LinkedIn access token (hidden, not stored): ").strip()
    if not token:
        print("Cancelled. Nothing was sent.")
        return 1
    try:
        post = publish(text, token, api)
    except urllib.error.HTTPError as error:
        print(f"LinkedIn refused the request ({error.code}): {error.read(500).decode(errors='replace')}", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError) as error:
        print(f"No clear answer ({error}). Check your LinkedIn profile before trying again.", file=sys.stderr)
        return 1
    print(f"Published: https://www.linkedin.com/feed/update/{post}/" if post else "Published.")
    try:
        done.parent.mkdir(parents=True, exist_ok=True)
        path.rename(done)
    except OSError as error:
        print(f"Could not move the draft ({error}). Do not publish it again.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nCancelled.")
