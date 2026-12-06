"""Write the extra-fine pitched-blade reactor case for a desktop run (Chmltech Online Journal, Vol. 106, Issue 31).

Issue 24 refined the reactor mesh by about 1.4 in each direction per level (coarse 72,891, medium 198,197, fine 503,510
cells in one 90-degree sector). This adds one more level on the same ladder, about 1.4 times finer again in every
direction (an estimated 1.3 to 1.4 million cells), using the Issue 24 model unchanged. Run it inside the stirred/
package (desktop/run_desktop.sh does all of this):
    python3 meshcost/reactor_xfine.py        # writes stirred/cases/pbt_xfine
    cd stirred
    python3 mesh.py cases/pbt_xfine
    python3 run.py cases/pbt_xfine 200000    # resumable; stops when Np and Nq settle (Issue 24's rule)
    python3 post.py cases/pbt_xfine > cases/pbt_xfine/post_out.json
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STIRRED = os.path.normpath(os.path.join(HERE, "..", "stirred"))   # the Issue 24 model, unchanged
sys.path.insert(0, STIRRED)
os.chdir(STIRRED)
import case as C

C.LEVELS["xfine"] = dict(nr1=70, nr2=14, nt45=39, nz1=39, nz2=101, surf=2, region=1)

if __name__ == "__main__":
    C.HERE = STIRRED
    print(C.make("pbt", "xfine"))
