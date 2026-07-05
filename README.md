# dynamo/log-report

A Terminal-Bench 2 (Harbor) task: parse an Apache-style access log into a small JSON
summary report at `/app/report.json`.

## Layout

- `task.toml` — task manifest (artifacts, metadata, environment/agent/verifier limits)
- `instruction.md` — the prompt the agent sees, with numbered success criteria
- `environment/` — the single Docker image (approved base pinned by `@sha256` digest) plus the seed `access.log`. No solution or tests are baked in.
- `solution/` — golden reference: `solve.sh` runs `solve.py`, writing `/app/report.json`
- `tests/` — verifier: `test.sh` runs `test_outputs.py` (pytest) and writes `reward.txt` + `ctrf.json` to `/logs/verifier/`. Uploaded only at verify time.

## Calibrate

Run from this directory (requires Docker + [Harbor](https://astral.sh/uv) `uv tool install harbor`):

```bash
harbor run -p . --agent oracle   # golden solution -> reward 1.0
harbor run -p . --agent nop      # no-op agent      -> reward 0.0
```

## Expected output

For the fixed input log, `/app/report.json` is:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

The verifier asserts these exact values (not merely that the file exists), so any wrong
or missing report scores 0.
