# Author: Mazvita Nhidza
# Title: arm_model.py
# Purpose: Defines simulation stage, and initializations

# importing simulation app in headless mode
from isaacsim.simulation_app import SimulationApp
simulation_app = SimulationApp({"headless": True})

# imports
import isaacsim.core.experimental.utils.stage as stage_utils
from isaacsim.core.simulation_manager import SimulationManager
from isaacsim.core.experimental.prims import Articulation
from pxr import UsdPhysics, UsdGeom, Gf, Sdf

def init_stage():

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

    return stage


def create_body(stage, path, position, dimensions, mass, color):

    # Rigid body coordinate frame
    body = UsdGeom.Xform.Define(stage, path)
    body.AddTranslateOp().Set(Gf.Vec3d(*position))

    # Geometry
    cube = UsdGeom.Cube.Define(stage, path + "/Geometry")
    cube.CreateSizeAttr(1.0)
    cube.AddScaleOp().Set(Gf.Vec3f(*dimensions))
    cube.CreateDisplayColorAttr().Set([Gf.Vec3f(*color)])

    # Physical properties
    UsdPhysics.RigidBodyAPI.Apply(body.GetPrim())
    UsdPhysics.CollisionAPI.Apply(cube.GetPrim())

    mass_api = UsdPhysics.MassAPI.Apply(body.GetPrim())
    mass_api.CreateMassAttr(mass)

    return body

def create_revolute_joint(stage, path, body0, body1, anchor0, anchor1):

    joint = UsdPhysics.RevoluteJoint.Define(stage, path)

    # Connect the two rigid bodies
    joint.CreateBody0Rel().SetTargets([Sdf.Path(body0)])
    joint.CreateBody1Rel().SetTargets([Sdf.Path(body1)])

    # Joint anchor relative to each body + frame orientation
    joint.CreateLocalPos0Attr(Gf.Vec3f(*anchor0))
    joint.CreateLocalPos1Attr(Gf.Vec3f(*anchor1))
    joint.CreateLocalRot0Attr(Gf.Quatf(1.0))
    joint.CreateLocalRot1Attr(Gf.Quatf(1.0))

    # Rotation axis 
    joint.CreateAxisAttr("Y")
    joint.CreateLowerLimitAttr(-90.0)
    joint.CreateUpperLimitAttr(90.0)

    # Disable collisions between connected bodies
    joint.CreateCollisionEnabledAttr(False)


    # Disable internal PD control for external effort control
    drive = UsdPhysics.DriveAPI.Apply(joint.GetPrim(), "angular")

    drive.CreateTypeAttr("force")
    drive.CreateStiffnessAttr(0.0)
    drive.CreateDampingAttr(0.0)
    drive.CreateMaxForceAttr(20.0)
    drive.CreateTargetPositionAttr(0.0)
    drive.CreateTargetVelocityAttr(0.0)

    return joint

def create_arm(stage):

    #Robot container
    UsdGeom.Xform.Define(stage, "/World/Arm")
    UsdGeom.Scope.Define(stage, "/World/Arm/Joints")

    #Base
    create_body(stage, "/World/Arm/Base", position=(0, 0, 0.10),
                dimensions=(0.30, 0.30, 0.20), mass=2.0, color=(0.4, 0.4, 0.4))

    #Vertical link
    create_body(stage, "/World/Arm/Link1", position=(0, 0, 0.40),
                dimensions=(0.06, 0.06, 0.40), mass=1.0, color=(0.2, 0.4, 0.8))

    #Horizontal link
    create_body( stage, "/World/Arm/Link2", position=(0.15, 0, 0.60),
                dimensions=(0.30, 0.06, 0.06),mass=0.5, color=(0.2, 0.8, 0.4))

    #Fix base to world
    fixed_joint = UsdPhysics.FixedJoint.Define(
        stage, "/World/Arm/Joints/BaseFixed"
    )

    fixed_joint.CreateBody1Rel().SetTargets(
        [Sdf.Path("/World/Arm/Base")]
    )

    fixed_joint.CreateLocalPos0Attr(
        Gf.Vec3f(0, 0, 0.10)
    )

    fixed_joint.CreateLocalPos1Attr(
        Gf.Vec3f(0, 0, 0)
    )

    #Shoulder joint
    create_revolute_joint(stage, "/World/Arm/Joints/Shoulder", body0="/World/Arm/Base",
                          body1="/World/Arm/Link1",anchor0=(0, 0, 0.10),anchor1=(0, 0, -0.20))

    #Elbow joint
    create_revolute_joint(stage, "/World/Arm/Joints/Elbow", body0="/World/Arm/Link1",
                          body1="/World/Arm/Link2", anchor0=(0, 0, 0.20),anchor1=(-0.15, 0, 0))

    # define the fixed-base articulation
    UsdPhysics.ArticulationRootAPI.Apply(fixed_joint.GetPrim())

    return str(fixed_joint.GetPath())


# MAIN
def main():

    try:
        # Initialize stage and arm
        stage = init_stage()
        arm_path = create_arm(stage)
        arm_art = Articulation(arm_path)

        # Initialize physics 
        dt = 1/60 # 60 Hz
        SimulationManager.setup_simulation(dt, "cpu")
        SimulationManager.initialize_physics()

        try:
            # Verify articulation
            print("Number of DOFs:", arm_art.num_dofs)
            print("DOF names:", arm_art.dof_names)

            assert arm_art.num_dofs == 2, "Expected two DOFs"

            # Identify joint indices
            shoulder = arm_art.dof_names.index("Shoulder")
            elbow = arm_art.dof_names.index("Elbow")

            print("Initial positions:", arm_art.get_dof_positions().numpy())

            # Simulate five seconds
            for i in range(300):

                # Apply different torque commands
                if i < 60:
                    efforts = [0.0, 0.0]
                elif i < 120:
                    efforts = [1.0, 0.0]
                elif i < 180:
                    efforts = [-1.0, 0.0]
                elif i < 240:
                    efforts = [0.0, 1.0]
                else:
                    efforts = [0.0, -1.0]

                # Apply effort 
                arm_art.set_dof_efforts(efforts,dof_indices=[shoulder, elbow])
                SimulationManager.step(steps=1)

                # current measurements
                positions = arm_art.get_dof_positions().numpy()
                velocities = arm_art.get_dof_velocities().numpy()

                # Print every 15 steps
                if (i+1)%15 == 0:

                    print(
                        f"Time: {(i + 1) * dt:.2f}s | "
                        f"Shoulder: {positions[0, shoulder]:.4f} rad | "
                        f"Elbow: {positions[0, elbow]:.4f} rad | "
                        f"Shoulder vel: {velocities[0, shoulder]:.4f} rad/s | "
                        f"Elbow vel: {velocities[0, elbow]:.4f} rad/s | "
                        f"Efforts: {efforts} Nm"
                    )

            print("Effort control test completed successfully")

        finally:
            SimulationManager.invalidate_physics()

    finally:
        simulation_app.close()


if __name__ == "__main__":
    main()
