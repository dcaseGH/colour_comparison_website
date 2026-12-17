# Colour Pair Voting

A local Flask website for comparing ten colours and recording preferences.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --host 127.0.0.1 --port 5000
```

Open `http://127.0.0.1:5000/` to vote and `http://127.0.0.1:5000/results` to view totals.

## Test

```bash
.venv/bin/python -m pytest
```
