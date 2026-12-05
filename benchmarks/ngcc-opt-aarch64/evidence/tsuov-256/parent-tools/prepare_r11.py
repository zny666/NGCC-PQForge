"""Freeze the committed and independently verified BiT256 source baseline."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE / "prepare_r10.py").read_text()
text = text.replace('NEXT = HERE.parent / "breadth-r10"', 'NEXT = HERE.parent / "breadth-r11"')
text = text.replace('95a071083177ccf19fc1c9a5131566254bae957f', 'f6ebdf430fa4c7bae48007a681d2409fcaf92ade')
text = text.replace('git("rev-parse", "origin/main")', 'git("rev-parse", "HEAD")')
text = text.replace('607df1a8666b5546f748c3b0e03ec1b2f96c5d4f535abb5860a645276b4ca222',
    'f97cbbe669feecef8e8733054c8968f1a1900b5050dfde32f89e96765a6964d9')
text = text.replace('2078', '2082')
text = text.replace('hash-33', 'sign-02').replace('Thunder-1024', 'BiT-512')
text = text.replace('thunder1024', 'bit512').replace('breadth-r10', 'breadth-r11')
exec(compile(text, str(HERE / "prepare_r11.py"), "exec"))
