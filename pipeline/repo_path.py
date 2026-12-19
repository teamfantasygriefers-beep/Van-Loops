"""Where the Van-Loops repo is: $VL_REPO, else ../van-loops beside this folder (the original layout),
else the folder above (when this pipeline lives inside the repo as pipeline/)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def _find():
    if os.environ.get('VL_REPO'): return os.path.abspath(os.environ['VL_REPO'])
    for p in (os.path.join(HERE, '..', 'van-loops'), os.path.join(HERE, '..')):
        if os.path.isfile(os.path.join(p, 'sw.js')): return os.path.abspath(p)
    raise SystemExit('Van-Loops repo not found: set VL_REPO')
REPO = _find()
