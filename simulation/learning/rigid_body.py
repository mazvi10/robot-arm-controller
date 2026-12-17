# Author: Mazvita Nhidza
# Title: rigid_body.py
# Purpose: To apply physics to a geometric body (FOR THE FIRST TIME!!)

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

# manual ground

ground = UsdGeom.Cube.Define(stage, "/World/Ground")
ground.CreateSizeAttr(1.0)
ground.AddTranslateOp().Set(Gf.Vec3d(0, 0, -0.05)) #postioning at 0,0,0
ground.AddScaleOp().Set(Gf.Vec3f(10,10,0.1)) # 10x10x0.1


prim2 = ground.GetPrim()
UsdPhysics.CollisionAPI.Apply(prim2)

#printing ground schemas
print(f"Ground schemas: {prim2.GetAppliedSchemas()}")


#closing
print("Sim was succesful")
simulation_app.close()








