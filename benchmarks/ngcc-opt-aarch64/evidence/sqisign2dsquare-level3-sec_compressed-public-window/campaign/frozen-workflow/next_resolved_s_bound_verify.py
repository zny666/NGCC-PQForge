"""Correct signature runner checksum replay while preserving the prior verifier."""
from pathlib import Path

original = Path(__file__).with_name("next_resolved_s_verify.py")
text = original.read_text()
before = '            fingerprint = checksum((keys[0][0], message, signed[0][2], b""))'
after = '''            checksum_message = bytes([message[0] ^ 128]) + message[1:]
            rejected = [api.verify(key[0], sig[2], checksum_message, (case + 7) % 16)
                        for api, key, sig in zip(apis, keys, signed)]
            assert rejected[0] == rejected[1] and rejected[0][0] != 0
            paired += 1
            fingerprint = checksum((keys[0][0], checksum_message, signed[0][2], b""))'''
assert text.count(before) == 1
text = text.replace(before, after)
before = '                public_case_fnv1a64=fingerprint))'
after = '''                checksum_message=checksum_message.hex(),
                modified_message_rejected=True,
                public_case_fnv1a64=fingerprint))'''
assert text.count(before) == 1
text = text.replace(before, after)
exec(compile(text, str(original), "exec"), globals())
