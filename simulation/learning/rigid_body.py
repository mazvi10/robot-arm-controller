# importing simulation app 
from isaacsim.simulation_app import SimulationApp

# headless mode
simulation_app = SimulationApp({"headless": True})

# stage imports
import isaacsim.core.experimental.utils.stage as stage_utils

from pxr import UsdGeom, UsdPhysics, Gf

# setting stage and defining axis and units

stage = stage_utils.create_new_stage()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)

UsdGeom.SetStageMetersPerUnit(stage, 1.0 ) # 0.01 is cm
UsdPhysics.SetStageKilogramsPerUnit(stage, 1.0)

#prims
root = UsdGeom.Xform.Define(stage, "/World") #root

cube = UsdGeom.Cube.Define(stage, "/World/Cube") #cube
cube.CreateSizeAttr(0.5) #sides of 0.5m
cube.AddTranslateOp().Set(Gf.Vec3d(0, 0, 2)) #postioning at 0,0,2

scene = UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")
scene.CreateGravityDirectionAttr(Gf.Vec3f(0,0,-1))
scene.CreateGravityMagnitudeAttr(9.81)

prim = cube.GetPrim()
UsdPhysics.RigidBodyAPI.Apply(prim)
UsdPhysics.CollisionAPI.Apply(prim)
cube_mass = UsdPhysics.MassAPI.Apply(prim)
cube_mass.CreateMassAttr(1.0)

#printing schema
print(prim.GetAppliedSchemas())

print(f"Mass: {cube_mass.GetMassAttr().Get()}")
print(f"Gravity magnitude: {scene.GetGravityMagnitudeAttr().Get()}")
print(f"Gravity direction: {scene.GetGravityDirectionAttr().Get()}")



print("Sim was succesful")

#closing
simulation_app.close()








