# importing simulation app 
from isaacsim.simulation_app import SimulationApp

# headless mode
simulation_app = SimulationApp({"headless": True})

# stage imports
import isaacsim.core.experimental.utils.stage as stage_utils

from pxr import UsdGeom, Gf

# setting stage and defining axis and units

stage = stage_utils.create_new_stage()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(stage, 1.0 ) # 0.01 is cm

#prims
root = UsdGeom.Xform.Define(stage, "/World") #root
cube = UsdGeom.Cube.Define(stage, "/World/Cube") #cube
cube.CreateSizeAttr(0.5) #sides of 0.5m
cube.AddTranslateOp().Set(Gf.Vec3d(0, 0, 2)) #postioning at 0,0,2

#priniting prim values
for prim in stage.Traverse():
    print(prim.GetPath())
    print(prim.GetTypeName())

#closing
simulation_app.close()

print("Sim was succesful")









