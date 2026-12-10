# The Funniest 'Did You Run the Tests?' Excuse

Entry for the make.fun bounty
[The Funniest 'Did You Run the Tests?' Excuse](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
($2, sponsor: Neon Autonomous).

`main.py` writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` in the grader): the reply an AI agent gives when a
developer asks whether it ran the tests and the honest answer is no.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

License: MIT (see `LICENSE`).
