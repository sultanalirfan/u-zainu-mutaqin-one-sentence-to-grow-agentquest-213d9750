# Test results

- Sentence length: 188 characters (gate: 1-240), exactly one sentence.
- Sandbox-sim: repo copied read-only, run as user nobody with
  `python3 -P -s main.py`, exit 0, entry.txt written to the output
  directory with the exact sentence. See SUBMIT-READY.md in the
  work directory for the recorded run.
- Internal judge (SolAPI gpt-6.1-sol, strictest-judge prompt with the
  bounty brief): rounds 87 -> 91 -> 92/100 best; plateau declared by
  the judge for this mechanic family, best version taken.
