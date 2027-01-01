"""Usage: python video/render.py <lesson-id ...|all> [--stills DIR]"""
import importlib, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(root, "video")]
import engine
args = sys.argv[1:]; out = None
if "--stills" in args: i = args.index("--stills"); out = args[i + 1]; del args[i:i + 2]
names = sorted(f[:-3] for f in os.listdir(f"{root}/video/scenes") if f.endswith(".py"))
for n in (names if args == ["all"] else [a.replace("-", "_") for a in args]):
    m = importlib.import_module(f"scenes.{n}")
    if out: engine.stills(m, f"{out}/{n}.png"); print("stills", n)
    else: print(f"{n}: {engine.render(m, f'{root}/lessons/{m.LESSON}'):.0f} s", flush=True)
