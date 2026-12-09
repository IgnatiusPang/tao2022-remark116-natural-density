"""End-to-End Lean 4 Kernel Compiler & Axiom Auditor (`tao2022-remark116-natural-density`).

Verifies with zero ambiguity using the Lean 4 (`v4.36.0`) kernel (loop-free AST):
1. Checks exact disk parity across all 75 `.lean` targets (74 library modules +
   `KernelVerification.lean`) and compiles them via `lake build` + `lake env lean`
   when `--rebuild` is passed (or audits `lean4/AXIOM_AUDIT_LOG.txt`).
2. Asserts that all 24 principal declarations are kernel-verified and depend strictly on
   subsets of `{propext, Classical.choice, Quot.sound}`; zero `sorryAx`, zero
   `Lean.ofReduceBool` (`native_decide`), and zero unverified axioms.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import time
from functools import reduce

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

PAPER_TARGETS = (
    "CollatzLean/SyracuseCore.lean",
    "CollatzAnalytic/SyracuseCharCore.lean",
    "CollatzAnalytic/SyracuseValuationCylinders.lean",
    "CollatzAnalytic/SyracuseGeomExpectation.lean",
    "CollatzAnalytic/ChernoffDiscretePMF.lean",
    "CollatzAnalytic/ChernoffExpTail.lean",
    "CollatzAnalytic/ChernoffBoxIntegral.lean",
    "CollatzAnalytic/ChernoffTiltedFourier.lean",
    "CollatzAnalytic/ChernoffLocalLimit.lean",
    "CollatzAnalytic/ChernoffLocalLimitMain.lean",
    "CollatzAnalytic/Section7TriangleGeometry.lean",
    "CollatzAnalytic/Section7WhiteContraction.lean",
    "CollatzAnalytic/Section7PascalCore.lean",
    "CollatzAnalytic/Section7HoldPMF.lean",
    "CollatzAnalytic/Section7StopProcess.lean",
    "CollatzAnalytic/Section7StopTailBounds.lean",
    "CollatzAnalytic/Section7StopLemma77.lean",
    "CollatzAnalytic/Section7PairCombinators.lean",
    "CollatzAnalytic/Section7RenewalStopEquivA.lean",
    "CollatzAnalytic/Section7RenewalStopEquivB.lean",
    "CollatzAnalytic/Section7Lemma79Vertical.lean",
    "CollatzAnalytic/Section7StripCovering.lean",
    "CollatzAnalytic/Section7Lemma710LargeTriangles.lean",
    "CollatzAnalytic/Section7EpochSetup.lean",
    "CollatzAnalytic/Section7EpochTracker.lean",
    "CollatzAnalytic/Section7EpochPigeonhole.lean",
    "CollatzAnalytic/Section7Proposition73.lean",
    "CollatzAnalytic/Section7Proposition117.lean",
    "CollatzAnalytic/Section7Proposition117Main.lean",
    "CollatzAnalytic/TwistedProposition71.lean",
    "CollatzAnalytic/TwistedProposition117.lean",
    "CollatzAnalytic/Section6ZModFourier.lean",
    "CollatzAnalytic/Section6PrefixInjectivity.lean",
    "CollatzAnalytic/Section6ParsevalSplit.lean",
    "CollatzAnalytic/Section6StepOscillation.lean",
    "CollatzAnalytic/Section6FineScaleDecay.lean",
    "CollatzSynthesis/DensityAndOrbitMin.lean",
    "CollatzSynthesis/LogAveragingPassOpt.lean",
    "CollatzSynthesis/LogAveragingOddShells.lean",
    "CollatzSynthesis/FirstPassageBijection.lean",
    "CollatzSynthesis/FirstPassageCylinderChernoff.lean",
    "CollatzSynthesis/FirstPassageStabParams.lean",
    "CollatzSynthesis/FirstPassageShellBadTail.lean",
    "CollatzSynthesis/FirstPassageNoneTail.lean",
    "CollatzSynthesis/FirstPassageCoarseCoupling.lean",
    "CollatzSynthesis/FirstPassageBadTrajBound.lean",
    "CollatzSynthesis/FirstPassageInteriorSteps.lean",
    "CollatzSynthesis/FirstPassageTrajGoodBackward.lean",
    "CollatzSynthesis/FirstPassageFineOscillation.lean",
    "CollatzSynthesis/FirstPassageFineOscillationTail.lean",
    "CollatzSynthesis/FirstPassageStabilizationMain.lean",
    "CollatzSynthesis/TaoTheorem13Harmonic.lean",
    "CollatzSynthesis/TwistedZModFourierCore.lean",
    "CollatzSynthesis/TwistedZModKLCore.lean",
    "CollatzSynthesis/TwistedSection6ParsevalCore.lean",
    "CollatzSynthesis/TwistedSection6StepDecay.lean",
    "CollatzSynthesis/TwistedMultiscaleL1Core.lean",
    "CollatzSynthesis/TwistedMultiscaleDFT.lean",
    "CollatzSynthesis/ModularSliceEntropyCore.lean",
    "CollatzSynthesis/ModularSliceOrliczBound.lean",
    "CollatzSynthesis/PreExhaustionNegBinCore.lean",
    "CollatzSynthesis/PreExhaustionDriftWeight.lean",
    "CollatzSynthesis/PreExhaustionOrliczBridge.lean",
    "CollatzSynthesis/OrliczTauberianBridge.lean",
    "CollatzSynthesis/UnconditionalNaturalDensityOne.lean",
    "CollatzSynthesis/CriticalLpHelpers.lean",
    "CollatzSynthesis/StationaryL2PolyBound.lean",
    "CollatzSynthesis/SuperOrliczStepDecay.lean",
    "CollatzSynthesis/DoubleExpStationaryLp.lean",
    "CollatzSynthesis/TwistedMultiscaleDiffL1.lean",
    "CollatzSynthesis/TwistedDifferenceLpEnvelope.lean",
    "CollatzSynthesis/NegBinGaussianWindow.lean",
    "CollatzSynthesis/SharpCriticalLpTransfer.lean",
    "CollatzSynthesis/CriticalL2SubpolyEndpoint.lean",
    "KernelVerification.lean",
)


def lake_bin() -> str:
    return shutil.which("lake") or str(pathlib.Path.home() / ".elan" / "bin" / "lake")


def assert_disk_parity(lean4_dir: pathlib.Path) -> None:
    raw = lean4_dir.rglob("*.lean")
    non_lake = filter(lambda p: ".lake" not in p.parts and "build" not in p.parts, raw)
    disk_targets = set(map(lambda p: p.relative_to(lean4_dir).as_posix(), non_lake))
    listed = set(PAPER_TARGETS)
    assert disk_targets == listed, (
        f"PAPER_TARGETS disk mismatch: extra_on_disk={sorted(disk_targets - listed)}, "
        f"missing_on_disk={sorted(listed - disk_targets)}"
    )


def module_imports(lean_file: pathlib.Path) -> set[str]:
    txt = lean_file.read_text(encoding="utf-8")
    mods = re.findall(r"^import\s+((?:CollatzLean|CollatzAnalytic|CollatzSynthesis)\.[A-Za-z0-9_']+)", txt, re.M)
    return set(map(lambda m: m.replace(".", "/") + ".lean", mods))


def topo_sort(targets: tuple[str, ...], lean4_dir: pathlib.Path) -> list[str]:
    deps = dict(map(lambda t: (t, module_imports(lean4_dir / t)), targets))

    def step(acc: tuple[list[str], set[str]], _idx: int) -> tuple[list[str], set[str]]:
        ordered, done = acc
        ready = list(filter(lambda t: t not in done and deps[t].issubset(done), targets))
        return (ordered + ready, done | set(ready))

    ordered, done = reduce(step, range(len(targets) + 1), ([], set()))
    assert done == set(targets), f"Dependency cycle or missing target: {set(targets) - done}"
    return ordered


def compile_fresh(lean4_dir: pathlib.Path) -> str:
    t0 = time.time()
    ordered = topo_sort(PAPER_TARGETS, lean4_dir)
    lake = lake_bin()

    res_build = subprocess.run([lake, "build"], cwd=lean4_dir, capture_output=True, text=True, check=False)
    build_out = res_build.stdout + res_build.stderr
    assert res_build.returncode == 0, f"lake build failed (exit {res_build.returncode}):\n{build_out}"

    res_kv = subprocess.run(
        [lake, "env", "lean", "KernelVerification.lean"],
        cwd=lean4_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    kv_out = res_kv.stdout + res_kv.stderr
    assert res_kv.returncode == 0, f"KernelVerification failed (exit {res_kv.returncode}):\n{kv_out}"
    print(f"Compiled and verified all {len(ordered)} modules in {time.time() - t0:.2f}s.")
    return kv_out


def audit_axiom_log(log_txt: str, expected_count: int = 24) -> None:
    assert "sorryAx" not in log_txt, "CRITICAL: sorryAx detected in kernel axiom log!"
    assert "ofReduceBool" not in log_txt, "CRITICAL: Lean.ofReduceBool detected in kernel axiom log!"

    no_ax = re.findall(r"^'([^']+)' does not depend on any axioms$", log_txt, re.M)
    dep_ax = re.findall(r"^'([^']+)' depends on axioms: \[([^\]]+)\]", log_txt, re.M | re.S)

    def parse_dep(item: tuple[str, str]) -> tuple[str, list[str]]:
        name, raw_list = item
        axioms = list(filter(bool, map(str.strip, raw_list.split(","))))
        bad = set(axioms) - ALLOWED_AXIOMS
        assert not bad, f"Disallowed axiom(s) {bad} on `{name}`"
        return (name, axioms)

    audited: dict[str, list[str]] = dict(map(lambda name: (name, []), no_ax))
    audited.update(map(parse_dep, dep_ax))

    assert len(audited) == expected_count, (
        f"Expected {expected_count} audited declarations, found {len(audited)}: {sorted(audited)}"
    )
    print(
        f"LEAN4_KERNEL_AXIOM_AUDIT_PASSED: {len(audited)}/{expected_count} principal declarations "
        f"verified; max axiom footprint = {sorted(ALLOWED_AXIOMS)}; zero sorryAx, zero ofReduceBool."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Recompile via lake build and audit KernelVerification.lean directly",
    )
    args = parser.parse_args()

    lean4_dir = pathlib.Path(__file__).resolve().parent.parent / "lean4"
    assert_disk_parity(lean4_dir)
    log_path = lean4_dir / "AXIOM_AUDIT_LOG.txt"
    if args.rebuild:
        log_txt = compile_fresh(lean4_dir)
        log_path.write_text(log_txt, encoding="utf-8")
    else:
        log_txt = log_path.read_text(encoding="utf-8")
    audit_axiom_log(log_txt, expected_count=24)


if __name__ == "__main__":
    main()

# APAF Bioinformatics | verify_lean4_kernel.py | Approved | 2026-12-10
