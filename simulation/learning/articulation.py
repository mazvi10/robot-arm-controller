# Author: Mazvita Nhidza
# Title: articulation.py
# Purpose: Loading and understanding articulations

# importing simulation app in headless mode
from isaacsim.simulation_app import SimulationApp
simulation_app = SimulationApp({"headless": True})

# imports
import isaacsim.core.experimental.utils.stage as stage_utils
from isaacsim.core.simulation_manager import SimulationManager
from isaacsim.core.experimental.prims import Articulation
from isaacsim.storage.native import get_assets_root_path
from pxr import UsdPhysics, UsdGeom, Gf

# stage initialization
stage = stage_utils.create_new_stage()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)

#units of measurement
UsdGeom.SetStageMetersPerUnit(stage, 1.0 ) #m
UsdPhysics.SetStageKilogramsPerUnit(stage, 1.0) #kg

#prims

#geometry
root = UsdGeom.Xform.Define(stage, "/World") #root
ground = UsdGeom.Cube.Define(stage,"/World/Ground") #ground
ground.CreateSizeAttr(1.0)
ground.AddTranslateOp().Set(Gf.Vec3d(0,0,-0.05))
ground.AddScaleOp().Set(Gf.Vec3f(10,10,0.1))

#physics
scene = UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")
scene.CreateGravityDirectionAttr(Gf.Vec3f(0,0,-1))
scene.CreateGravityMagnitudeAttr(9.81)

prim = ground.GetPrim()
UsdPhysics.CollisionAPI.Apply(prim)

# assets
path = get_assets_root_path()
franka = stage_utils.add_reference_to_stage(path + "/Isaac/Robots/FrankaRobotics/FrankaPanda/franka.usd", "/World/Franka")
franka_art = Articulation(str(franka.GetPath()))

#setting up simulation
SimulationManager.setup_simulation(1/60, "cpu") # 60Hz and device:cpu
SimulationManager.initialize_physics()

#DOFs
print(f"Number of DOF: {franka_art.num_dofs}, Names of DOF: {franka_art.dof_names}")

#stepping
for i in range(120):
    SimulationManager.step(steps = 1)
    step_count = SimulationManager.get_num_physics_steps() 
    if (step_count%10 == 0):
        joint_velocities = franka_art.get_dof_velocities().numpy()
        joint_locations = franka_art.get_dof_positions().numpy()
        print(f"Step: {step_count}")
        print(f"Joint locations: {joint_locations}")
        print(f"Joint velocities: {joint_velocities}")

SimulationManager.invalidate_physics()

#closing
print("Sim was succesful")
simulation_app.close()





 
