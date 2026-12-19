# Module 2 - Lesson 3: Four-digit passcode checker

## Goal

Check whether a made-up passcode contains exactly four digits and matches the
practice code `4821`.

Do not type a real password or PIN into this practice program.

## Check text without converting it

Keep the passcode as text. That way, a passcode like `0007` keeps its leading
zeroes. Check its length with `len(passcode)` and check its characters with
`passcode.isdigit()`.

This check does not need `try` / `except`: it does not convert the passcode
to a number. The `try` / `except` pattern from Lesson 2 is useful when an
operation can raise an error, such as converting text to an integer.

## Try it

Run `practice_03_password_checker.py` and enter the examples below. The
checker first verifies the four-digit format, then compares it with
`PRACTICE_PASSCODE`.

Test these made-up examples:

- `4821` should pass because it matches the practice code.
- `4820` should fail because it does not match.
- `123` should fail because it is too short.
- `12a4` should fail because it contains a letter.
- `0007` has four digits but should fail because it does not match.
