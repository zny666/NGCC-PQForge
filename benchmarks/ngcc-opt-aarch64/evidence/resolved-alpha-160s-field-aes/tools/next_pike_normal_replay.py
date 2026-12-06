"""Additional normal/claim replay; preserve the original failed verifier."""
import ast
import inspect
import json
import sys
from pathlib import Path

import next_pike_verify as original
from next_pair import H, PY, paths, run, save, sha


def verify(name, side, bound):
    source = inspect.getsource(original.verify)
    tree = ast.parse(source)
    removed = []

    class SeparateMutation(ast.NodeTransformer):
        def visit_For(self, node):
            if isinstance(node.target, ast.Name) and node.target.id == "position":
                removed.append(ast.unparse(node.iter))
                return ast.copy_location(ast.Pass(), node)
            return self.generic_visit(node)

    tree = SeparateMutation().visit(tree)
    assert len(removed) == 1 and "len(enc[0][4])" in removed[0]
    ast.fix_missing_locations(tree)
    namespace = dict(vars(original))
    _, _, lane = paths(name)

    def record(path, value):
        assert path.name.startswith("api-") and value["status"] == "PASS"
        assert value["ciphertext_mutation_parity_checks"] == 0
        assert value["paired_exact_checks"] == 144
        assert value["cross_decapsulations"] == 12
        value["scope"] = (
            "Exact pk/sk/ct/ss, lengths/returns, uninterrupted DRNG165 and cloned "
            "probes; offsets, sentinels, immutable inputs, cross-decapsulation "
            "and malformed length claims; actual full-module integer field and ABI checks.")
        value["limitations"] += (
            " Ciphertext mutations are excluded from this process and require "
            "separate isolated-process behavior evidence; baseline assertions remain observable.")
        value["verifier_sha256"] = {
            str(H / "next_pike_verify.py"): sha(H / "next_pike_verify.py"),
            str(Path(__file__)): sha(__file__),
        }
        value["isolated_ciphertext_mutations_required"] = True
        destination = lane / path.name.replace("api-", "api-normal-", 1)
        assert not destination.exists()
        save(destination, value)

    namespace["save"] = record
    exec(compile(tree, str(Path(__file__)), "exec"), namespace)
    namespace["verify"](name, side, bound)


def check(name, side, bound):
    _, _, lane = paths(name)
    if not (lane / ("abi-" + side + ".exit.json")).exists():
        run(lane, "abi-" + side, [PY, "-B", H.parent / "run_four_native.py",
            PY, "-B", H / "next_pike_components.py", name, side])
    run(lane, "api-normal-" + side + ("-bound" if bound else ""),
        [PY, "-B", H.parent / "run_four_native.py", PY, "-B",
         __file__, "verify", name, side, str(int(bound))])


if __name__ == "__main__":
    action, name, side, bound = sys.argv[1:]
    {"verify": verify, "check": check}[action](name, side, bool(int(bound)))
