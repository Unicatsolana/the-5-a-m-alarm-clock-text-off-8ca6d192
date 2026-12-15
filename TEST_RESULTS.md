# Checks on the finished entry

The line `main.py` writes:

> Wake up. I have read your search history from 1:47 a.m. We need to talk after coffee.

What was checked:

- Length: 85 characters, inside the allowed 1-140.
- Shape: a single non-blank line of UTF-8 text.
- Ending: the last character is a period.

## Running it locally

```sh
python3 main.py /tmp/alarm-fix-test
```

Reading `/tmp/alarm-fix-test/entry.txt` back gives 86 bytes: the 85
characters above plus one trailing newline, on one line, closing with a
period. That is a pass.

With no argument the script writes to `/output/entry.txt` instead. With
an argument it treats that argument as the folder and writes
`entry.txt` inside it.

## Where the line came from

Forty candidate texts were scored for humor, surprise, and clarity. The
top twelve then played a 66-pairing round robin, judged on which line
was funnier first, then on freshness, clean punch, and staying on the
subject of a 5 a.m. alarm texting its owner. Candidate #1 finished
10-1; its only loss was to #3, the better-lighting line, which landed
the cleaner single punch. Three lines tied at 9-2 behind it, and their
head-to-head results ordered them #2 (the morning-person TED Talk),
#5 (the 2 a.m. text from an ex), and #3. Before the result was locked,
#5 — the candidate least like the winner — got one more direct shot at
#1 and lost again, so the winner was not swapped. The full scores,
pairing matrix, and standings live in CANDIDATES.md.
