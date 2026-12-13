#!/usr/bin/env bash
# Rebuild every Lean project that backs a LEAN claim and print `#print axioms` for each
# headline theorem. Projects that are not checked out next to this repository are skipped
# and reported as SKIPPED (never as passing).
#
# Usage:  bash scripts/axioms.sh            # sibling checkouts are looked for in ..
#         SIBLINGS=/path/to/checkouts bash scripts/axioms.sh
#
# Expected: every line reads "depends on axioms: [propext, Classical.choice, Quot.sound]".
# Any `sorryAx` or `ofReduceBool` in the output is a failure.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
SIBLINGS="${SIBLINGS:-$(cd "$HERE/.." && pwd)}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
status=0

run() {  # run <label> <project dir> <imports> <theorem>...
  local label="$1" dir="$2" imports="$3"; shift 3
  echo "== $label"
  if [ ! -d "$dir" ]; then echo "SKIPPED (not checked out at $dir)"; return; fi
  echo "commit: $(git -C "$dir" rev-parse --short HEAD 2>/dev/null || echo n/a)"
  local f="$TMP/$label.lean"
  printf '%s\n' "$imports" > "$f"
  for t in "$@"; do echo "#print axioms $t" >> "$f"; done
  if ! (cd "$dir" && nice lake build >"$TMP/$label.build" 2>&1); then
    echo "BUILD FAILED"; tail -20 "$TMP/$label.build"; status=1; return
  fi
  local out; out="$(cd "$dir" && nice lake env lean "$f" 2>&1)"
  echo "$out"
  if echo "$out" | grep -q -E "sorryAx|ofReduceBool|error"; then status=1; fi
}

run this-repo "$HERE/lean" $'import Erdos307\nimport K1\nimport Nearmiss\nimport CloseCert' \
  Erdos307.forcing Erdos307.disjoint_of_solution \
  Erdos307.no_unbounded_family_coprime307 Erdos307.MinSize.allOdd_card_ge_1414 \
  Erdos307.TwoCycleWindow.theorem2 Erdos307.TwoCycleWindow.theorem2_sig \
  Erdos307.K1.recip_sum_rule Erdos307.K1.recip_one Erdos307.K1.recip_neg_one \
  Erdos307.K1.card_mod8_general Erdos307.K1.value_card_pos Erdos307.K1.value_card_neg \
  Erdos307.K1.odd_giugaNumber_card Erdos307.K1.odd_ppn_card \
  Erdos307.K1.erdos307_all_odd_laws Erdos307.K1.erdos307_all_odd_card_mod8 \
  Erdos307.K1.erdos307_all_odd_mod16 \
  Erdos307.PrimeReciprocalGraph.turan_chromatic_mass Erdos307.PrimeReciprocalGraph.prime_reciprocal_sum_ge_two \
  Erdos307.two_solutions Erdos307.sq_dvd_det Erdos307.sq_inter_dvd \
  Erdos307.TwoInP.two_mem_reciprocity Erdos307.TwoInP.t6_coprime_pure_2adic \
  Erdos307.TwoInP.t6_coprime_all Erdos307.TwoInP.t6_prime_all \
  Nearmiss.lemmaC_det_identity Nearmiss.partnerMap_dd2 Nearmiss.lemmaC_i Nearmiss.lemmaC_ii \
  Nearmiss.tauStar_quadratic Nearmiss.tauStar_smaller_root Nearmiss.tau_limit_point Nearmiss.five_sixteenths_sub_tauStar \
  Nearmiss.ri_stepA Nearmiss.ri_stepB Nearmiss.ri_tau Nearmiss.cycle_exists_below \
  Nearmiss.GapLadderInputs.tower Nearmiss.gap_above_tauStar Nearmiss.lock_sum_corrected Nearmiss.lock_pair_eq_corrected \
  Nearmiss.capT_admissible \
  CloseCert.isSolution_of_check CloseCert.half_solution

run unit-fraction-solutions "$SIBLINGS/unit-fraction-solutions/lean" 'import Erdos307' \
  Erdos307.coprime_one_notMem_solved \
  Erdos307.OddLength.odd_giuga_value_card_mod_eight Erdos307.OddLength.odd_znam_card_mod_eight \
  Erdos307.OddLength.odd_giuga_card_ne_14_22 Erdos307.OddLength.odd_znam_card_ne_12_20 \
  Erdos307.Reciprocity.znam_type Erdos307.Reciprocity.giuga_type

run palomar-unit-fractions "$SIBLINGS/palomar-unit-fractions" 'import Solution' \
  UnitFractions.erdos307_coprime_one_notMem

run palomar-odd-length "$SIBLINGS/palomar-odd-length" 'import Solution' \
  OddLength.odd_giuga_card_mod_eight OddLength.odd_znam_card_mod_eight \
  OddLength.odd_giuga_card_ne_14_22 OddLength.odd_znam_card_ne_12_20

run aso-turan-lean "$SIBLINGS/aso-turan-lean" 'import Solution' \
  AsoTuran.conjecture_4_1 AsoTuran.conjecture_4_1_connected

exit $status
