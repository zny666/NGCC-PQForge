"""Seal primitive test bytes and normalized final-table publication hashes."""
import json
import shutil
from pathlib import Path
from next_pair import R, C, save, sha

def main():
    ev=R/"benchmarks/ngcc-opt-aarch64/evidence"
    package=ev/"compass-sig-384-rejection"
    for q in ("2081281","8380417"):
        for file in (C/"focus-compass-sig-rejection-r182"/q).iterdir():
            if file.suffix in (".c",".json",".log"):
                target=package/"primitive"/q/file.name
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(file,target)
    shutil.copy2(R/"tools/verify_compass_rejection_evidence.py",package/"tools/verify_compass_rejection_evidence.py")
    shutil.copy2(__file__,package/"tools"/Path(__file__).name)
    save(package/"manifest.json",{str(p.relative_to(package)):sha(p) for p in package.rglob("*")
         if p.is_file() and p.name!="manifest.json"})
    table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    table.write_text(table.read_text())
    cohort=ev/"compass-rejection-cohort"
    pub=json.loads((cohort/"publication.json").read_text())
    pub.update(comparison_sha256=sha(table),manifest_sha256=sha(package/"manifest.json"))
    save(cohort/"publication.json",pub)
    save(cohort/"manifest.json",{str(p.relative_to(cohort)):sha(p) for p in cohort.rglob("*")
         if p.is_file() and p.name!="manifest.json"})
    index=R/"benchmarks/ngcc-opt-aarch64/README.md"
    index.write_text(index.read_text()+"\n[Scloud+ SME 小输出乘法完整尝试](evidence/scloud-cs-sme-attempts/README.md)。\n")
    import sys
    sys.path.insert(0,str(R/"tools"))
    import verify_compass_rejection_evidence as verifier
    print(json.dumps(verifier.validate(package),indent=2))

if __name__=="__main__":
    main()
