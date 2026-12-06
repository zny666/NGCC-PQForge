"""Build the draft assembly library and run its bounded native model checks."""
from next_pair import H,C,PY,run
lane=H/"phoenix-rename-draft"
run(lane,"native-library",["clang","-dynamiclib","-march=armv8.4-a+crypto+sha3",
    lane/"keccak.S",C/"abi8.S","-o",lane/"draft.dylib"])
run(lane,"native-model",[PY,"-B",H.parent/"run_four_native.py",PY,"-B",
    H/"next_phoenix_rename_native.py"])
