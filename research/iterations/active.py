"""Replay verified increments of the open campaigns without opening new keys."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from replay import run, HERE

# Each line names an offline verifier. No image extraction or network access.
STEPS = """
062/baskets/addition.py
062/baskets/fifth.py
062/baskets/four.py
062/baskets/intervals.py
062/baskets/reviewer/audit.py
062/baskets/reviewer/cancellation/check.py
062/baskets/tails.py
062/benchmark/verify_benchmark.py
062/extension/independent/seals/ab180.py
062/extension/independent/seals/amend.py
062/extension/independent/seals/containers/containers.py
062/extension/independent/seals/containers/dinau.py
062/extension/independent/seals/containers/kadi.py
062/extension/independent/seals/counterpart.py
062/extension/independent/seals/die112.py
062/extension/independent/seals/grain.py
062/extension/independent/seals/ketiro.py
062/extension/independent/seals/kh.py
062/extension/independent/seals/kh_score.py
062/extension/independent/seals/loom.py
062/extension/independent/seals/malia.py
062/extension/independent/seals/order.py
062/extension/independent/seals/paforms.py
062/extension/independent/seals/paseja.py
062/extension/independent/seals/sare.py
062/extension/independent/seals/strokes.py
062/extension/independent/seals/transfer.py
062/extension/independent/seals/villa.py
062/extension/independent/seals/wu_score.py
062/extension/independent/seals/za.py
062/extension/independent/test_coverage.py
062/extension/liability.py
062/flocks/review.py
062/linked/check_census.py
062/linked/verify_linked.py
062/mask_test.py --held
062/predict.py --held
062/rations/forecast.py
062/rations/forecast.py --held
062/rations/verify_rations.py
062/rosters/verify_rosters.py
062/score.py
062/transfer/frames.py
063/incidence/verify.py
063/physical/animal/check.py
063/physical/animal/qe/check.py
063/physical/check.py
063/physical/control/review.py
063/physical/copy/a_select.py
063/physical/copy/check.py
063/physical/copy/order_check.py
063/physical/matrix.py
063/physical/omitted/check.py
064/challenge/check_challenges.py
064/challenge/collation/check.py
064/challenge/field/check.py
064/challenge/incidence.py
064/challenge/revision/compare.py
064/challenge/revision/pressure.py
064/challenge/revision/value.py
064/challenge/units.py
064/surface/check.py
064/syntax/bars.py
064/syntax/pose.py
064/syntax/registers.py
064/syntax/spacing.py
065/306/check.py
065/accounts.py
065/adversary/check.py
065/adversary/check_sara.py
065/common/pair.py
065/common/width.py
065/contra/compare.py
065/contra/width/check.py
065/cross.py
065/deduct.py
065/heading/verify_heading.py
065/ht125/check.py
065/khsigns/check.py
065/new/catalogue.py
065/oil/verify_oil.py
065/packages.py
065/petras/check.py
065/rate_review/check.py
065/rate_review/units/check.py
065/surface/check.py
066/surfaces/check.py
066/surfaces/fr/check.py
066/surfaces/other307/audit.py
066/surfaces/other307/screen.py
066/surfaces/syme/check.py
066/surfaces/syme/thera/check.py
066/surfaces/syme/thera/ki.py
066/surfaces/syme/thera/neighbours.py
066/surfaces/syme/thera/triple.py
067/affix/kh_transfer/check.py
067/affix/secondsite/check.py
067/affix/verify_affix.py
""".strip().splitlines()


def invoke(step):
    rel, *args = step.split()
    out = run(HERE / rel, *args).strip().splitlines()
    print("PASS", step, out[-1][:150] if out else "", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--all", action="store_true", help="include historical and released campaigns")
    ap.add_argument("--jobs", type=int, choices=(1, 2, 3, 4), default=2)
    ap.add_argument("campaigns", nargs="*", help="open campaign ids, e.g. 065")
    args = ap.parse_args()
    completed = int(json.loads((HERE/"state.json").read_text())["completed_through"])
    live = [s for s in STEPS if int(s.split("/")[0]) > completed]
    ids = {s.split("/")[0] for s in live}
    if not set(args.campaigns) <= ids:
        ap.error(f"Available ids {sorted(ids)}")
    steps = [s for s in live if not args.campaigns or s.split("/")[0] in args.campaigns]
    assert steps and len(steps) == len(set(steps))
    if args.all:
        print(run(HERE/"replay.py", "--all").strip(), flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(invoke, steps))
    print(f"Passed {len(steps)} open-campaign checks. Research judgments remain provisional.")


if __name__ == "__main__":
    main()
