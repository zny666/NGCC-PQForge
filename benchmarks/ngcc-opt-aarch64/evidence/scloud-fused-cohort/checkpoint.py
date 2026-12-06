"""Record validated final Scloud release and preserve the complete report audit."""
import json
import shutil
from next_pair import H,R,C,save,sha
import next_focus_scloud_final as final
import sys
sys.path.insert(0,str(R/"tools"))
from verify_scloud_fused_evidence import validate

def main():
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence/scloud-fused-cohort"
    dest.mkdir()
    audit=R.parent/"deliverables/pqforge-acceleration/audit.json"
    a=json.loads(audit.read_text())
    assert not a["errors"] and not a["unpaired"]
    assert a["audits"]["scloud_fused_release_packages"]==8
    reviews=[]
    for p in final.PARAMETERS:
        d=dest.parent/(p.lower()+"-fused-squeeze")
        validate(d)
        reviews.append(dict(parameter=p,path=d.name,manifest_sha256=sha(d/"manifest.json")))
    shutil.copy2(audit,dest/"full-report-audit.json")
    shutil.copy2("/tmp/pqforge_progress.py",dest/"report-generator.py")
    shutil.copy2(__file__,dest/"checkpoint.py")
    shutil.copy2("/tmp/pqforge-focus-scloud-publish.log",dest/"initial-package-failure.log")
    save(dest/"publication.json",dict(state="RELEASED",workflow="scloud-fused-cohort",
        profiles=reviews,comparison_sha256=sha(R/"benchmarks/ngcc-opt-aarch64/comparison.csv"),
        native_limit=4,excluded=["UVW","UVW-KEM"],
        package_correction="Submitted Scloud KAT contains all ten records, numbered 0..9; final audit requires exact equality with archived submitted bytes."))
    (dest/"README.md").write_text("""# Scloud+ 融合输出发布核验

八组参数的源码、编译依赖、三方各 90 个原始样本、API/RNG/页面/ABI 检查、
二次构建与主树构建均通过独立核验。publication.json 索引逐参数完整发布包。
每组完整提交 KAT 包含 10 条记录，最终包保存提交文件并要求生成内容逐字节一致。
初次打包中错误的 100 条记录断言已更正；保留该失败日志。

完整报告核验覆盖 119 个候选、589 个参数组合，552 组当前优化参数都有成对证据。
full-report-audit.json 中 errors 和 unpaired 均为空。
report-generator.py 保留此次报告生成逻辑及其运行环境引用。
最终性能数据直接替换 comparison.csv 对应操作行。
""")
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
    print("SCLOUD CHECKPOINT VERIFIED",len(reviews),flush=True)
if __name__=="__main__":main()
