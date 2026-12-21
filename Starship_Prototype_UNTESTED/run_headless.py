import sys,os,runpy
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
os.environ['STARSHIP_BUILD_DIR']=str(root)
runpy.run_path(str(root/'Starship_Prototype_UNTESTED.FCMacro'),run_name='__main__')
