# Author: Mazvita Nhidza
# Title: rigid_body.py
# Purpose: To apply physics to a geometric body (FOR THE FIRST TIME!!)

# importing simulation app in headless mode
from isaacsim.simulation_app import SimulationApp
simulation_app = SimulationApp({"headless": True})

# imports
import isaacsim.core.experimental.utils.stage as stage_utils
from isaacsim.core.simulation_manager import SimulationManager
from isaacsim.core.experimental.prims import RigidPrim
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

# Physics stepping

rigid_cube = RigidPrim("/World/Cube") # wrap to make rigid prim
SimulationManager.setup_simulation(1/60, "cpu") # 60Hz and device:cpu
SimulationManager.initialize_physics()

time_passed = 0.0

# loop for 120 steps
for i in range(120):
    SimulationManager.step(steps = 1)
    step_count = SimulationManager.get_num_physics_steps() 
    positions, orientations = rigid_cube.get_world_poses()
    time_passed = SimulationManager.get_simulation_time()
    if (step_count%10 == 0):
        print(f"Step {step_count}")
        print(f"Elapsed time: {time_passed}")
        print(f"Z-position: {positions.numpy()[0][2]}")


SimulationManager.invalidate_physics()


#closing
print("Sim was succesful")
simulation_app.close()








