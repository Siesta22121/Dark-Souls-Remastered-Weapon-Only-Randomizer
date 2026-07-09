import os
import sys

base = sys._MEIPASS
tcl_lib = os.path.join(base, "tcl_library")
tk_lib = os.path.join(base, "tk_library")
if os.path.isdir(tcl_lib):
    os.environ["TCL_LIBRARY"] = tcl_lib
if os.path.isdir(tk_lib):
    os.environ["TK_LIBRARY"] = tk_lib
