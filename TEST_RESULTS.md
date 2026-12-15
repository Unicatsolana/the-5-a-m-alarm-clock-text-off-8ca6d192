# Test results

Run 1, fresh write of main.py:

```sh
python3 ~/workspace/makefun-alarm-5am/main.py /tmp/alarm-test
cat /tmp/alarm-test/entry.txt
```

Output:

```text
wrote /tmp/alarm-test/entry.txt (85 chars)
Wake up. I have read your search history from 1:47 a.m. We need to talk after coffee.
```

Checks against the bounty rules:

- Length 85 characters, inside the 1-140 limit. Pass.
- Single line, file is 86 bytes with the trailing newline. Pass.
- Ends with a period. Pass.
- Text matches the intended entry word for word. Pass.

Run 2, after tightening validate() to reject tabs, double
spaces, and non-ASCII text. Same command, same output line,
85 chars. Negative cases fed straight to validate():

```text
rejected ok: entry must be 1-140 chars, got 141
rejected ok: entry must end with a period
rejected ok: entry must use single spaces only
rejected ok: entry must use single spaces only
rejected ok: entry must fit on a single line
entry validates ok, 85 chars
```

The guard rejects bad input; the shipped entry still passes.
