"""Explicit SQISquare release: preserve evidence, stage source, verify main, then table."""
import csv
import fcntl
import io
import json
from pathlib import Path
import re
import shlex
import sys

from next_pair import H, R, PY, run, save, sha, selected_config_equal
from next_parameter_descriptor import merge, published_profile, published_compiled_source
from next_sqisquare_build_support import PARAMETERS, frozen, install_route, paths, raw_paths
from next_sqisquare_timing_review import review

sys.path.insert(0, str(H.parent / "breadth-r04"))
from publish import Archive, encode, digest, archivable, nonbinary

WORKFLOW = "sqisquare-public-window"
DESCRIPTOR = "vendor/ngcc-opt-aarch64/sign-25/implementation.json"
OPERATIONS = ("keygen", "sign", "verify", "end_to_end")


def destination(parameter):
    assert parameter in PARAMETERS
    return R / "benchmarks/ngcc-opt-aarch64/evidence" / (parameter.lower() + "-public-window")


def replace_rows(before, parameter, previous, statistics):
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    selected = [row for row in old if
                (row["candidate_id"], row["parameter"]) == ("sign-25", parameter)]
    assert selected == previous and len(selected) == 4
    assert {row["operation"] for row in selected} == set(OPERATIONS)
    replacements = {}
    for row in selected:
        assert row["category"] == "sign" and row["backend"] == "AArch64_Assembly"
        updated = dict(row, samples="90")
        stat = statistics["wall"]["candidate"][row["operation"]]
        assert stat["samples"] == 90
        for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            updated[key] = f"{stat[key]:.6f}"
        replacements[row["operation"]] = updated
    result = [replacements[row["operation"]] if row in selected else row for row in old]
    assert [row for row in result if row["candidate_id"] != "sign-25" or
            row["parameter"] != parameter] == [row for row in old if row not in selected]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(result)
    return stream.getvalue().encode(), [replacements[op] for op in OPERATIONS]


def verify_api(parameter, side, lane):
    proof = json.loads((lane / ("api-" + side + "-bound.json")).read_text())
    reference = lane / "installed/prefix/lib/pqforge/modules/sign-25/lib" / (
        "lib" + parameter + ".so")
    target = lane / side / "build/modules/sign-25/lib" / ("lib" + parameter + ".so")
    assert proof["status"] == "PASS" and proof["parameter"] == parameter
    assert proof["integer_checks"] == 192 and proof["paired_exact_checks"] == 108
    assert proof["cross_verifications"] == 72 and proof["altered_message_rejections"] == 30
    assert proof["malformed_length_rejections"] == 24
    assert proof["coordinator_sha256"] == sha(H / "next_sqisquare_full_verify.py")
    assert proof["guarded_allocator_sha256"] == sha(H / "next_guarded_region.py")
    assert proof["api_wrapper_sha256"] == sha(H.parent / "breadth-r06/parent_signature_api.py")
    assert proof["abi_library_sha256"] == sha(lane / "abi.dylib")
    assert proof["libraries"] == [dict(path=str(p), sha256=sha(p)) for p in (reference, target)]
    assert proof["raw_sha256"] == {str(p): sha(p) for p in raw_paths(lane)}
    assert json.loads((lane / ("abi-" + side + ".exit.json")).read_text())["exit"] == 0
    return proof


def archive_prior(archive, parameter, lane):
    audit_path = lane / "prior-evidence-audit.json"
    prior = json.loads(audit_path.read_text())
    assert prior["status"] == "PASS" and prior["profiles"] == 16
    record = next(item for item in prior["records"] if item["parameter"] == parameter)
    previous = json.loads((lane / "previous-table-rows.json").read_text())
    assert previous == record["previous_table_rows"]
    archive.copy(audit_path, "previous/evidence-audit.json")
    archive.files["previous/table-rows.json"] = encode(previous)
    for key in ("original_plan", "original_results"):
        archive.copy(Path(prior[key]), "previous/" + key + ".json", prior[key + "_sha256"])
    plan = json.loads(Path(prior["original_plan"]).read_text())
    archive.copy(Path(plan["baseline_manifest"]), "previous/baseline-manifest.json",
                 plan["baseline_manifest_sha256"])
    for index, (path, value) in enumerate(plan["build_reports_sha256"].items()):
        receipt_path = Path(path)
        archive.copy(receipt_path, f"previous/build-{index}.json", value)
        receipt = json.loads(receipt_path.read_text())
        assert receipt["build_exit"] == 0
        for rel, value in receipt["inputs_sha256"].items():
            archive.copy(Path(receipt["source_snapshot"]) / rel,
                         f"previous/original-build-{index}/source/" + rel, value)
    assert len(record["raw_sha256"]) == 6
    for path, value in record["raw_sha256"].items():
        archive.copy(Path(path), "previous/raw/" + Path(path).name, value)
    for library in record["libraries"].values():
        assert sha(library["path"]) == library["sha256"]
        archive.cache_only[library["path"]] = library["sha256"]
    archive.files["previous/measurement-record.json"] = encode(record)
    return previous


def write_archive(dest, archive):
    archive.files["artifact-origins.json"] = encode(archive.origins)
    archive.files["manifest.json"] = encode({rel: digest(data) for rel, data in archive.files.items()})
    assert not dest.exists()
    for rel, data in archive.files.items():
        path = dest / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)
    for rel, value in json.loads((dest / "manifest.json").read_text()).items():
        assert sha(dest / rel) == value


def extend_archive(dest, files):
    manifest = json.loads((dest / "manifest.json").read_text())
    for rel, value in manifest.items():
        assert sha(dest / rel) == value
    origins = json.loads((dest / "artifact-origins.json").read_text())
    for rel, data in files.items():
        origins[rel] = dict(sha256=digest(data), generated_by=str(Path(__file__).resolve()))
    files["artifact-origins.json"] = encode(origins)
    for rel, data in files.items():
        path = dest / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        manifest[rel] = digest(data)
    save(dest / "manifest.json", manifest)


def stage(parameter):
    lane = frozen(parameter)
    result = review(parameter)
    assert result["decision"] == "PROMOTE"
    for filename in ("parent-verification.json", "reference-flags-parity.json",
                     "current-baseline-verification.json", "kat-parity.json"):
        assert json.loads((lane / filename).read_text())["status"] == "PASS"
    for side in ("candidate", "parent", "current"):
        verify_api(parameter, side, lane)
    archive = Archive()
    previous = archive_prior(archive, parameter, lane)
    root, baseline = lane / "candidate/project", lane / "installed/project"
    accepted = json.loads((root / DESCRIPTOR).read_text())
    old = json.loads((baseline / DESCRIPTOR).read_text())
    dest = destination(parameter)
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        current = json.loads((R / DESCRIPTOR).read_text())
        merged, peers = merge(accepted, old, current, parameter)
        bindings = {p: published_profile(R, "sign-25", p, current["overrides"][p])
                    for p in peers}
        selected_rel = "vendor/ngcc-opt-aarch64/sign-25/glue/" + parameter + "/fp.c"
        changes = {DESCRIPTOR: encode(merged), selected_rel: (root / selected_rel).read_bytes()}
        assert not (baseline / selected_rel).exists() and not (R / selected_rel).exists()
        dependencies = json.loads((lane / "dependency-closure.json").read_text())
        assert str((root / selected_rel).resolve()) in dependencies
        assert dependencies[str((root / selected_rel).resolve())] == sha(root / selected_rel)
        for path in (root / "vendor/ngcc-opt-aarch64/sign-25").rglob("*"):
            if not path.is_file():
                continue
            rel = str(path.relative_to(root))
            if rel in changes:
                continue
            assert (baseline / rel).read_bytes() == path.read_bytes()
            if (R / rel).read_bytes() != path.read_bytes():
                assert str(path.resolve()) not in dependencies and path.suffix in (".c", ".h")
                published_compiled_source(R, "sign-25", parameter, rel, sha(R / rel))
        for path in (R / "vendor/ngcc-opt-aarch64/sign-25").rglob("*"):
            if path.is_file() and not (root / path.relative_to(R)).exists():
                assert path.suffix in (".c", ".h")
                published_compiled_source(R, "sign-25", parameter,
                                          str(path.relative_to(R)), sha(path))
        table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
        replace_rows(table.read_bytes(), parameter, previous, result["statistics"])
        for path in lane.iterdir():
            if path.is_file() and archivable(path) and nonbinary(path):
                archive.copy(path, "campaign/" + path.name)
        for side in ("candidate", "parent", "current"):
            receipt_path = lane / side / "build/sign-25.build.json"
            receipt = json.loads(receipt_path.read_text())
            archive.copy(receipt_path, side + "/build.json")
            archive.copy(lane / side / "build/sign-25.build.log", side + "/build.log")
            for rel, value in receipt["inputs_sha256"].items():
                archive.copy(Path(receipt["source_snapshot"]) / rel, side + "/source/" + rel, value)
        for path in (baseline / "vendor/ngcc-opt-aarch64/sign-25").rglob("*"):
            if path.is_file() and nonbinary(path):
                archive.copy(path, "previous/source/" + str(path.relative_to(baseline)))
        for filename in ("dependency-closure.json", "reference-dependency-closure.json"):
            for path, value in json.loads((lane / filename).read_text()).items():
                archive.copy(Path(path), "source-closure/" + str(Path(path)).lstrip("/"), value)
        for path, value in result["raw_sha256"].items():
            archive.copy(Path(path), "raw/" + Path(path).name, value)
        for side in ("installed", "candidate"):
            archive.tree(lane / ("kat-" + side), "generated-kat/" + side, full=True)
        archive.tree(lane / "verification-helpers", "tools/frozen", full=True)
        workflow_hashes = json.loads((lane / "workflow-sha256.json").read_text())
        for filename, value in workflow_hashes.items():
            archive.copy(lane / "workflow" / filename, "campaign/frozen-workflow/" + filename, value)
        for filename in ("next_sqisquare_release.py", "next_sqisquare_release_preflight.py",
                         "next_sqisquare_report_evidence.py"):
            archive.copy(H / filename, "tools/" + filename)
        archive.copy(H.parent / "breadth-r04/publish.py", "tools/archive/publish.py")
        for path in (H.parent / "four-worker-budget/budget.py",
                     H.parent / "four-worker-budget/sitecustomize.py",
                     H.parent / "run_four_native.py"):
            archive.copy(path, "tools/budget/" + path.name)
        for filename in ("ngcc_kat.c", "drng.c", "drng.h"):
            archive.copy(lane / "installed/project/vendor/ngcc/api" / filename,
                         "runner-source/" + filename)
        archive.copy(H.parent / "breadth-r06/parent_signature_api.py",
                     "tools/api-dependencies/parent_signature_api.py")
        archive.copy(lane / "installed/project/tools/ngcc_runner.c", "runner-source/ngcc_runner.c")
        archive.tree(lane / "installed/project/src/core", "runner-source/core", full=True)
        archive.files["parent-review.json"] = encode(result)
        projection = dict(status="PASS", selected_profile=parameter,
                          preserved_other_profiles=peers, other_profile_publications=bindings,
                          published_config=merged, selected_profile_entry_equal=True)
        archive.files["campaign/descriptor-projection.json"] = encode(projection)
        publication = dict(candidate_id="sign-25", parameter=parameter, decision="PROMOTE",
            workflow=WORKFLOW, state="SOURCE_STAGED", statistics=result["statistics"],
            replaced_rows=previous, descriptor_projection=projection,
            accepted_source_inputs_sha256=json.loads(
                (lane / "candidate/build/sign-25.build.json").read_text())["inputs_sha256"],
            comparison_scope="参考实现→当前优化实现（同批测量）",
            incremental_comparison_scope="冻结的已优化实现→新优化实现（同批测量，3×30样本）",
            cache_only_identities=archive.cache_only,
            staged_source_sha256={rel: digest(data) for rel, data in changes.items()})
        archive.files["publication.json"] = encode(publication)
        archive.files["README.md"] = (
            f"# {parameter} AArch64 优化证据\n\n"
            "固定公开指数采用窗口幂运算；保持有限域表示、平方根规范化、签名编码和随机数接口。\n\n"
            "参考、冻结当前与候选各 3×30 样本；完整 API、整数模型、ABI、100 组生成 KAT "
            "及独立父级重建通过。主目录验证完成后更新性能表。\n\n"
            "生成 KAT 完整文件逐字节一致；未与官方向量作一致性声明。"
            "整数与 ABI 检查为有界普通原生验证。\n").encode()
        write_archive(dest, archive)
        for rel, data in changes.items():
            path = R / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        save(lane / "source-stage-receipt.json", dict(status="PASS",
             source_changes=publication["staged_source_sha256"], table_unchanged=True))
    print("SQISQUARE SOURCE STAGED", parameter, flush=True)


def main(parameter):
    lane = frozen(parameter)
    dest = destination(parameter)
    publication = json.loads((dest / "publication.json").read_text())
    assert publication["state"] == "SOURCE_STAGED"
    assert json.loads((lane / "source-stage-receipt.json").read_text())["status"] == "PASS"
    install_route()
    import next_pair
    next_pair.candidate(parameter, main=True)
    reference = lane / "installed/prefix/lib/pqforge/modules/sign-25/lib" / (
        "lib" + parameter + ".so")
    library = lane / "main/build/modules/sign-25/lib" / ("lib" + parameter + ".so")
    run(lane, "abi-main", [PY, "-B", H / "next_sqisquare_full_verify.py", parameter,
        reference, library, lane / "abi.dylib", lane / "api-main-bound.json", *raw_paths(lane)])
    api = verify_api(parameter, "main", lane)
    accepted = json.loads((lane / "candidate/build/sign-25.build.json").read_text())
    receipt_path = lane / "main/build/sign-25.build.json"
    receipt = json.loads(receipt_path.read_text())
    assert receipt["build_exit"] == 0 and receipt["modules"][0]["sha256"] == sha(library)
    dependencies = {}
    cwd = lane / "main/work/sign-25"
    for index, line in enumerate((lane / "main/build/sign-25.build.log").read_text().splitlines()):
        if not line.startswith("clang ") or " -c " not in line:
            continue
        argv = shlex.split(line)
        argv.remove("-c")
        out = argv.index("-o")
        del argv[out:out + 2]
        tag = f"dependency-main-{index}"
        run(lane, tag, [*argv, "-M", "-MT", "proof"], cwd)
        text = (lane / (tag + ".log")).read_text().replace("\\\n", "")
        for rule in re.split(r"(?:^|\n)[^\n:]+:\s*", text)[1:]:
            for item in shlex.split(rule):
                path = Path(item)
                path = (path if path.is_absolute() else cwd / path).resolve()
                if path.is_file():
                    dependencies[str(path)] = sha(path)
    assert dependencies
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        snapshot = Path(receipt["source_snapshot"])
        for rel, value in receipt["inputs_sha256"].items():
            assert sha(snapshot / rel) == value
        for key in ("compile_flags", "cxxflags", "assembly_flags"):
            assert receipt[key].replace(str(R), "<ROOT>") == accepted[key].replace(
                str(lane / "candidate/project"), "<ROOT>")
        config = json.loads((snapshot / DESCRIPTOR).read_text())
        trial = json.loads((lane / "candidate/project" / DESCRIPTOR).read_text())
        peers = selected_config_equal(trial, config, parameter)
        selected_config_equal(trial, json.loads((R / DESCRIPTOR).read_text()), parameter)
        bindings = {p: published_profile(R, "sign-25", p, config["overrides"][p]) for p in peers}
        differences = {rel: dict(accepted=accepted["inputs_sha256"].get(rel),
                               main=receipt["inputs_sha256"].get(rel))
            for rel in set(accepted["inputs_sha256"]) | set(receipt["inputs_sha256"])
            if accepted["inputs_sha256"].get(rel) != receipt["inputs_sha256"].get(rel)}
        added = {}
        for rel in differences:
            assert str((R / rel).resolve()) not in dependencies
            assert rel in receipt["inputs_sha256"]
            if rel != DESCRIPTOR:
                assert Path(rel).suffix in (".c", ".h")
                if rel not in accepted["inputs_sha256"]:
                    added[rel] = published_compiled_source(
                        R, "sign-25", parameter, rel, receipt["inputs_sha256"][rel])
        trial_dependencies = json.loads((lane / "dependency-closure.json").read_text())
        compiled_bindings = {}
        for path, value in dependencies.items():
            source = Path(path)
            alternatives = [source]
            if source.is_relative_to(R):
                alternatives.append(lane / "candidate/project" / source.relative_to(R))
            if source.is_relative_to(lane / "main/work"):
                alternatives.append(lane / "candidate/work" / source.relative_to(lane / "main/work"))
            expected = next((str(p.resolve()) for p in alternatives
                             if str(p.resolve()) in trial_dependencies), None)
            assert expected is not None and trial_dependencies[expected] == value, path
            compiled_bindings[path] = dict(accepted_dependency=expected, sha256=value)
            if source.is_relative_to(R / "vendor/ngcc-opt-aarch64"):
                rel = str(source.relative_to(R))
                assert value == accepted["inputs_sha256"][rel] == receipt["inputs_sha256"][rel]
            if source.is_relative_to(R / "tools/compat"):
                rel = source.relative_to(R)
                assert value == sha(lane / "candidate/project" / rel)
        report = dict(status="PASS", workflow=WORKFLOW, parameter=parameter,
            actual_workspace=str(R), compiled_source_inputs_equal_accepted=True,
            normal_flags_equal=True, main_dependency_closure=dependencies,
            accepted_dependency_bindings=compiled_bindings,
            unrelated_parameter_source_differences=differences,
            preserved_other_profile_descriptor_publications=bindings,
            added_other_profile_source_publications=added,
            library=dict(path=str(library), sha256=sha(library)),
            api_checks=api["paired_exact_checks"], integer_checks=api["integer_checks"],
            raw_sha256=api["raw_sha256"])
        files = {"main-workspace/build.json": receipt_path.read_bytes(),
                 "main-workspace/build.log": (lane / "main/build/sign-25.build.log").read_bytes(),
                 "main-workspace/verified.json": encode(report),
                 "main-workspace/api.json": (lane / "api-main-bound.json").read_bytes(),
                 "main-workspace/abi.log": (lane / "abi-main.log").read_bytes()}
        for rel, value in receipt["inputs_sha256"].items():
            files["main-workspace/source/" + rel] = (snapshot / rel).read_bytes()
            assert digest(files["main-workspace/source/" + rel]) == value
        extend_archive(dest, files)
        save(lane / "main-verification.json", report)
    print("SQISQUARE ACTUAL MAIN VERIFIED", parameter, flush=True)


def release(parameter):
    lane = frozen(parameter)
    dest = destination(parameter)
    from next_sqisquare_report_evidence import validate
    # Fully validate the sealed package before editing the final table.
    validate(dest, released=False)
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        publication = json.loads((dest / "publication.json").read_text())
        assert publication["state"] == "SOURCE_STAGED"
        selected_config_equal(json.loads((lane / "candidate/project" / DESCRIPTOR).read_text()),
                              json.loads((R / DESCRIPTOR).read_text()), parameter)
        for rel, value in publication["staged_source_sha256"].items():
            if rel != DESCRIPTOR:
                assert sha(R / rel) == value
        table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
        before = table.read_bytes()
        after, rows = replace_rows(before, parameter, publication["replaced_rows"],
                                   publication["statistics"])
        publication.update(state="RELEASED", rows=rows, source_table_sha256=digest(before),
                           published_table_sha256=digest(after))
        receipt = dict(status="PASS", workflow=WORKFLOW, parameter=parameter,
                       main_workspace_verified=True, prior_raw_preserved=True,
                       replaced_rows=4, added_rows=0, source_table_sha256=digest(before),
                       published_table_sha256=digest(after))
        wall = publication["statistics"]["wall"]
        readme = (f"# {parameter} AArch64 优化证据\n\n"
            "固定公开指数采用窗口幂运算；保持有限域表示、平方根规范化、签名编码和随机数接口。\n\n"
            f"相对同批参考实现，端到端均值降低 {wall['e2e_reduction_percent']['mean']:.6f}%，"
            f"中位数降低 {wall['e2e_reduction_percent']['median']:.6f}%；"
            f"相对冻结的当前实现，均值降低 {wall['incremental_reduction_percent']['mean']:.6f}%，"
            f"中位数降低 {wall['incremental_reduction_percent']['median']:.6f}%。每方 3×30 样本。\n\n"
            "完整 API、整数模型、ABI、100 组生成 KAT、独立父级重建及实际主目录重建验证通过。"
            "六份此前原始样本、旧源码和旧表行已完整保留。\n\n"
            "[原始样本](raw/) · [验收统计](parent-review.json) · "
            "[主目录验证](main-workspace/verified.json) · [此前样本](previous/raw/)\n\n"
            "生成 KAT 完整文件逐字节一致；未与官方向量作一致性声明。"
            "整数与 ABI 检查为有界普通原生验证。\n").encode()
        extend_archive(dest, {"publication.json": encode(publication),
                            "release-receipt.json": encode(receipt), "README.md": readme})
        assert table.read_bytes() == before
        table.write_bytes(after)
        index = table.parent / "README.md"
        index.write_text(index.read_text() + f"\n\n[{parameter} 优化证据]"
                         f"(evidence/{dest.name}/README.md)。\n")
        save(lane / "publication-receipt.json", receipt)
        validate(dest)
    print("SQISQUARE FINAL TABLE RELEASED", parameter, flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 3 and sys.argv[2] in PARAMETERS
    {"stage": stage, "main": main, "release": release}[sys.argv[1]](sys.argv[2])
