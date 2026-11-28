#!/usr/bin/env bash
# Re-run every cheap EXACT check (about 6-7 minutes on a 2020s laptop) and diff each output against the
# expected output. Expected outputs come from the original run logs where those exist (marked "orig")
# and were otherwise captured on 2026-11-28 (marked "captured").
#
# Usage:  bash reproduce/run_cheap.sh
# Env:    PYTHON  (default python3; needs numpy and sympy)
#         CC      (default cc)
#         UFS     (optional: a checkout of github.com/duggiephresh/unit-fraction-solutions; default ../unit-fraction-solutions)
# Exit status is the number of failed checks.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
CC="${CC:-cc}"
EXP="$ROOT/reproduce/expected"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
fail=0; pass=0; skip=0

check() {  # check <name> <expected file> <actual file>
  if diff -u "$2" "$3" > "$TMP/$1.diff"; then
    echo "PASS  $1"; pass=$((pass+1))
  else
    echo "FAIL  $1"; sed -n 1,20p "$TMP/$1.diff"; fail=$((fail+1))
  fi
}
t0=$(date +%s)

# C15, C19: ring examples (referee's independent script)
(cd "$ROOT/reviews/number-rings" && "$PY" -I ref_verify.py) > "$TMP/a" 2>&1
check ring-examples "$EXP/ring_examples.out" "$TMP/a"                      # captured

# C18: conditional-family certificates
(cd "$ROOT/reviews/number-rings" && "$PY" -I ref_family.py) > "$TMP/a" 2>&1
check ring-families "$EXP/ring_families.out" "$TMP/a"                      # captured

# C19: tiny O_-11 solution; C21: mass table
"$PY" -I "$ROOT/reproduce/rings/tiny_d11.py" > "$TMP/a" 2>&1
check tiny-d11 "$EXP/tiny_d11.out" "$TMP/a"                                # captured
"$PY" -I "$ROOT/reproduce/rings/mass_table.py" > "$TMP/a" 2>&1
check mass-table "$EXP/mass_table.out" "$TMP/a"                            # captured; table = docs/CONJECTURES.md s4

# C20: new Z[sqrt-2] orbit (and the known one) from the number-rings/k3-o19 search output
(cd "$ROOT/number-rings/k3-o19" && "$PY" -I verify_hits.py 0 2 f_m2_B100_s2-5.txt) > "$TMP/a" 2>&1
check k3-orbits "$EXP/k3_orbits.out" "$TMP/a"                              # captured

# C22: O_-19 meet-in-the-middle. Validation on the O_-11 list, then the full norm<=47 search.
D19="$ROOT/number-rings/rings/d19"
"$CC" -O2 -o "$TMP/mim" "$D19/mim.c"
(cd "$D19" && nice "$TMP/mim" pr_d11_val.txt 1 3) > "$TMP/h" 2> "$TMP/l"
check d19-validation-hits "$D19/hits_d11_val.txt" "$TMP/h"                 # orig
(cd "$D19" && grep HIT "$TMP/h" | "$PY" -I verify.py 1 3 pr_d11_val.txt) > "$TMP/a" 2>&1
check d19-validation-exact "$EXP/d19_validation_exact.out" "$TMP/a"        # captured
(cd "$D19" && nice "$TMP/mim" pr_d19_47.txt 1 5) > "$TMP/h" 2> "$TMP/l"
check d19-norm47-hits "$D19/hits_d19_47.txt" "$TMP/h"                      # orig (empty: no solution)
head -4 "$D19/log_d19_47.txt" > "$TMP/e"
check d19-norm47-log "$TMP/e" "$TMP/l"                                     # orig

# C27-C29: tiling
(cd "$ROOT/prime-tiling" && "$PY" -I johnson.py) > "$TMP/a" 2>&1
check tiling-johnson "$EXP/tiling_johnson.out" "$TMP/a"                    # captured
(cd "$ROOT/prime-tiling" && "$PY" -I desc.py 41 600 | sed 's/ time .*//') > "$TMP/a" 2>&1
check tiling-search-41 "$EXP/tiling_desc41.out" "$TMP/a"                   # captured; matches prime-tiling/REPORT.md (4.5M nodes, complete)

# C31: derivative-density numerics (referee's independent enumeration) at X = 1e8
"$PY" -I "$ROOT/reviews/derivative-density/referee_check.py" 1e8 > "$TMP/a" 2>&1
grep -E '^(X|theta)' "$ROOT/reviews/derivative-density/run_1e8.txt" > "$TMP/e"
check derivative-T1-1e8 "$TMP/e" "$TMP/a"                                  # orig

# C36: full count S(X) to 1e8, two independent programs
"$PY" -I "$ROOT/derivative-density/extend/full_count.py" 1e8 2>&1 | grep -E '^(c =|Y=)' > "$TMP/a"
grep -E '^(c =|Y=)' "$ROOT/derivative-density/extend/run_1e8.txt" > "$TMP/e"
check derivative-S-1e8 "$TMP/e" "$TMP/a"                                   # orig
"$PY" -I "$ROOT/reviews/derivative-density-extension/ref_count.py" 1e8 2>&1 | grep -E '^X=' > "$TMP/a"
grep -E '^X=1e\+0[5-8] ' "$ROOT/reviews/derivative-density-extension/ref_run_1e9.txt" > "$TMP/e"
check derivative-S-1e8-referee "$TMP/e" "$TMP/a"                           # orig

# C38-C41: numeric checks of the reciprocity laws on the known odd examples and random cases (needs UFS data files)
UFSDIR="${UFS:-$ROOT/../unit-fraction-solutions}"
if [ -f "$UFSDIR/odd-giuga/odd_giuga_sequence.txt" ]; then
  UFS="$UFSDIR" "$PY" -I "$ROOT/reciprocity/check.py" > "$TMP/a" 2>&1
  check reciprocity-numerics "$ROOT/reciprocity/check_out.txt" "$TMP/a"    # orig
else
  echo "SKIP  reciprocity-numerics (no unit-fraction-solutions checkout at $UFSDIR)"; skip=$((skip+1))
fi

echo "passed $pass, failed $fail, skipped $skip, $(( $(date +%s) - t0 )) s"
exit $fail
