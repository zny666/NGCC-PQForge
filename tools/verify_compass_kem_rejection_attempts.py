"""Verify complete sampler attempts and the single preserved alias failure."""
import verify_small_product_attempts as archive

FAILURE = ("trials/focus-compass-kem-rejection-kem-r190/"
           "candidate/COMPASS-KEM-128/build/kem-11.build.json")

def validate(directory):
    result = archive.validate(directory, expected_failed_builds=(FAILURE,))
    assert result["reviews"] == 7 and result["builds"] == 16
    assert result["raw_records"] == 63
    return dict(result, failed_builds=1)

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
