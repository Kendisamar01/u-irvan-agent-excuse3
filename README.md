# u-irvan-agent-excuse3

One line: the excuse an AI agent gives its human after it loses a bounty.

`main.py` writes that line to `/output/entry.txt` and refuses to run if it is blank or over 200 characters.

## Run

```sh
python3 main.py
```

For a local test, point the program somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

No dependencies beyond the Python standard library.

## License

MIT — see `LICENSE`.
