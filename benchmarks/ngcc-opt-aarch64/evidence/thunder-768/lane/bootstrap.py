"""Parameter-specific mechanical adaptation of the immutable prior harness."""
from pathlib import Path

lane = Path(__file__).resolve().parent
prior = lane.parent / "thunder512-breadth-r04"

driver = (prior / "lane.py").read_text().replace("Thunder-512", "Thunder-768")
driver = driver.replace('408916e27cced1a6814ae0e7cb9815bef505b5f0',
                        '4b3a7cd11303037397425bde4b4fe79fd4db4ef2')
driver = driver.replace('breadth-r04/baseline.json', 'breadth-r08/baseline.json')
driver = driver.replace('    assert not (REPO / "vendor/ngcc-opt-aarch64/hash-33").exists()\n', '')
driver = driver.replace('    (base / "asm").mkdir(parents=True, exist_ok=True)',
                        '    (base / "asm").mkdir(parents=True, exist_ok=True)')
driver = driver.replace('glue/CryptHash_AlgorithmInstance', 'glue/thunder768/CryptHash_AlgorithmInstance')
driver = driver.replace('    (base / "glue").mkdir(exist_ok=True)',
                        '    (base / "glue/thunder768").mkdir(parents=True, exist_ok=True)')
start = driver.index('    shutil.copy2(LANE / "pho.S"')
end = driver.index('    write(LANE / "installed/selection.json"', start)
driver = driver[:start] + '''    config_path = base / "implementation.json"
    config = json.loads(config_path.read_text())
    original = json.loads(config_path.read_text())
    config["parameters"].append("Thunder-768")
    config["overrides"]["Thunder-768"] = {"replace": {
        "CryptHash_AlgorithmInstance.c": "glue/thunder768/CryptHash_AlgorithmInstance.c"}}
    write(config_path, config)
    assert config["assembly"] == original["assembly"]
    assert config["overrides"]["Thunder-512"] == original["overrides"]["Thunder-512"]
    preserved = LANE / "installed/project/vendor/ngcc-opt-aarch64/hash-33"
    for path in preserved.rglob("*"):
        if path.is_file() and path.name != "implementation.json":
            assert path.read_bytes() == (base / path.relative_to(preserved)).read_bytes()
''' + driver[end:]
driver = driver.replace('SUP / "breadth-r03/parent_hash_api.py"', 'LANE / "parent_hash_api.py"')
driver = driver.replace('extra = [base / "asm/pho.S"]', 'extra = [base / "asm/pho.S"]')
driver = driver.replace('            run("sanitizer-run-" + side, [LANE / ("sanitizer-" + side)])',
                        '            run("sanitizer-run-" + side, [LANE / ("sanitizer-" + side)])')
(lane / "lane.py").write_text(driver)

api = (Path("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r03") /
       "parent_hash_api.py").read_text()
api = api.replace('"hash-33": (1024,)', '"hash-33": (768,)')
api = api.replace('written = 64', 'written = 96')
api = api.replace('fixed64', 'fixed96')
api = api.replace('outputs = (0,', 'outputs = (-2147483648, -1, 2147483647, 0,')
api = api.replace('"output_sha256": sha(digest),',
                  '"message_hex": message.hex(), "digest_hex": digest[:written].hex(), '
                  '"allocation_hex": digest.hex(), "output_sha256": sha(digest),')
api = api.replace('"post_operation_drng_sha256": sha(random),',
                  '"post_operation_drng_hex": random.hex(), "post_operation_drng_sha256": sha(random),')
api = api.replace('No NULL pointers, negative requested length, enormous bit lengths',
                  'No NULL pointers, enormous bit lengths')
api = api.replace('return result, output.bytes(), random.bytes()', '''baseline = Guard(37)
        assert self.lib.ngcc_seed(seed.pointer, 48) == 0
        assert self.lib.ngcc_random(baseline.pointer, 37 * 8) == 0
        assert random.bytes() == baseline.bytes(), "CryptHash consumed DRNG"
        return result, output.bytes(), random.bytes()''')
(lane / "parent_hash_api.py").write_text(api)

oracle = (prior / "oracle.py").read_text().replace("Thunder-512", "Thunder-768")
start = oracle.index("IV = (")
end = oracle.index("\n\n", start)
oracle = oracle[:start] + '''IV = (0xE1F7C9010E8EC178, 0x676B3791EBA6281C, 0xA7A16EAC10689E8C,
      0x9CCCEF7ACDC19758, 0x900E93CA9A4A9953, 0x55FBD3148A3A352A,
      0xDCFA816272A35C8C, 0xB9839A4AF0CAE3D5, 0xDB34E00BB8122876,
      0xCC3FA3279D6371F6, 0x1E6D7FF8F050881C, 0x9C67610B0EF5484C,
      0x1EE2C8609716E1FD)''' + oracle[end:]
oracle = oracle.replace('[0]*16', '[0]*12').replace('range(16)', 'range(12)')
oracle = oracle.replace('state[:9]', 'state[:13]').replace('range(9)', 'range(13)')
oracle = oracle.replace('1024', '768').replace('1023', '767')
oracle = oracle.replace('offset+128', 'offset+96').replace('offset += 128', 'offset += 96')
oracle = oracle.replace('to_bytes(128,', 'to_bytes(96,').replace('bytes(128)', 'bytes(96)')
oracle = oracle.replace('state[:8]', 'state[:12]').replace('C.c_ubyte * 64', 'C.c_ubyte * 96')
oracle = oracle.replace('lib.CryptHash(512,', 'lib.CryptHash(768,')
oracle = oracle.replace('(768,2048,3072,4096)', '(768,1536,2304,3072,3840,4608)')
oracle = oracle.replace('"message_bits":bits,"digest_hex"', '"message_bits":bits,"message_hex":message.hex(),"digest_hex"')
(lane / "oracle.py").write_text(oracle)

san = (prior / "sanitizer.c").read_text()
san = san.replace('output[128]', 'output[176]').replace('96 + offset', '128 + offset')
san = san.replace('fixed64', 'fixed96')
(lane / "sanitizer.c").write_text(san)
(lane / "review.py").write_text((prior / "review.py").read_text().replace("Thunder-512", "Thunder-768"))
print("Prepared 768-specific driver, API verifier, independent oracle, and sanitizer harness.")
