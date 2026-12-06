"""Fresh exact-integer and ABI screen for the interleaved eight-lane kernel."""
import next_focus_compass_acc_screen as screen
from next_pair import C,H,run,sha,save
screen.L=C/"focus-compass-accumulate8-screen-r141"
source=H/"compass_accumulate8.S"
def invoke(folder,tag,argv,cwd=None):
    argv=[source if str(a)==str(H/"compass_accumulate.S") else a for a in argv]
    return run(folder,tag,argv,cwd)
screen.run=invoke
screen.sha=lambda p:sha(source if str(p)==str(H/"compass_accumulate.S") else p)
if __name__=="__main__":
    screen.main()
    save(screen.L/"adapter.json",dict(helper_sha256=sha(__file__),source_sha256=sha(source)))
