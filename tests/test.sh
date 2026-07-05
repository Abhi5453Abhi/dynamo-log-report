#!/bin/bash
# Verifier entrypoint. pytest and pytest-json-ctrf are baked into the single
# environment/Dockerfile, so this script installs nothing at verify time.
#
# Do NOT use `set -e`: a failing test run must still write reward.txt = 0
# rather than abort, otherwise Harbor sees no reward file and errors out.

mkdir -p /logs/verifier

# Run the suite and emit a CTRF JSON report to the verifier log directory.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

# Translate pytest's exit code into the Harbor reward contract
# (/logs/verifier/reward.txt: 1 = pass, 0 = fail).
if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# Always exit 0 so Harbor reads the reward file instead of treating a failing
# test run as a verifier crash.
exit 0
