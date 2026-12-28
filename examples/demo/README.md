# Try the number check in 30 seconds

Asha Verma is a fictional user. Her profile and proof bank are in this folder.

```
python3 scripts/check_numbers.py examples/demo/draft-v1.txt examples/demo/asha-profile.md examples/demo/asha-proof-bank.md
python3 scripts/check_numbers.py examples/demo/draft-v2.txt examples/demo/asha-profile.md examples/demo/asha-proof-bank.md
```

`draft-v1.txt` claims 45% and 200,000 chats. Her proof bank says 38% and about 120,000, so the check fails with exit 1. `draft-v2.txt` uses the true numbers and passes.
