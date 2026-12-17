"""Run the migrated production scripts in an isolated, relocatable copy."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("task", choices=["preview", "film", "boards", "models", "assets"])
parser.add_argument("times", nargs="*", type=float)
args = parser.parse_args()
if args.times and (args.task != "preview" or any(not 0 <= s < 105 for s in args.times)):
    parser.error("only preview accepts times in [0,105)")
(root/"build").mkdir(exist_ok=True)
stage = Path(tempfile.mkdtemp(dir=root/"build", prefix=args.task+"-"))
work = stage/"work"
film = work/"film"
(film/"out").mkdir(parents=True)
(film/"renders").mkdir()
(work/"frames").mkdir()
(stage/"output").mkdir()
print("Build directory:", stage, flush=True)
for source in (root/"work", root/"work/film"):
    for file in source.glob("*.py"):
        # Original Blender scripts embed the production machine's absolute paths.
        text = file.read_text(encoding="utf-8")
        prefix = work.as_posix().replace(chr(39), chr(92)+chr(39)) + "/"
        (stage/file.relative_to(root)).write_text(text.replace("/workspace/work/", prefix), encoding="utf-8")
shutil.copy2(root/"work/film/mux.sh", film/"mux.sh")
shutil.copytree(root/"work/raw", work/"raw")
shutil.copytree(root/"work/film/plates", film/"plates")

def run(*cmd):
    print("+", *cmd, flush=True)
    subprocess.run(cmd, cwd=film, check=True, env={**os.environ, "OPENBLAS_NUM_THREADS":"1"})

def py(name,*extra):
    run(sys.executable, name+".py", *extra)

def blender(name):
    run("blender", "-b", "-t", "2", "--python-exit-code", "1", "-P", str(film/(name+".py")))

if args.task == "preview":
    py("captions")
    py("check", *map(str,args.times or [0.2,3.1,13.9,17.3,24.1,36.58,45.1,52.17,72.17,82.08,96.98,103.66]))
elif args.task == "film":
    py("captions")
    py("soundtrack")
    py("encode")
    run("sh","mux.sh")
    run("ffprobe","-v","error","-show_entries","stream=width,height,duration,codec_name,nb_frames","../../output/AI-Design-105s.mp4")
elif args.task == "boards":
    py("board")
elif args.task == "models":
    blender("packmodels")
elif args.task == "assets":
    for name in ("home","variants","mep","revise","encore","door","corrected"):
        blender(name)
    py("finish")
print("Completed", stage)
