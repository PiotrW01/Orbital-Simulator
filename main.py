from ursina import * # pyright: ignore[reportWildcardImportFromLibrary]
from ursina.main import Ursina
from ursina.shaders.lit_with_shadows_shader import lit_with_shadows_shader


from state import State
from physics import PE
from gui import GUI
from body import Body


app = Ursina()
cam = EditorCamera()
DirectionalLight().look_at(Vec3(1, -1, -1))
threshold = 1000
camera.clip_plane_far = 100000000
camera.clip_plane_near = 0.1
camera.fov = 60

planet = Body(
    Entity(position=Vec3(0,0,0), model='sphere', color=color.orange, shader=lit_with_shadows_shader, scale=12742),
    None,
    mass=5.9722e24
)

height = planet.radius + 200
satellite = Body(
    Entity(position=Vec3(height,0,0), model='sphere', color=color.red, shader=lit_with_shadows_shader, scale=50),
    planet,
    mass=200
)

#path = [e*5 for e in Circle().vertices]

#path.append(path[0])
#e = Entity(model=Pipe(path=path, cap_ends=False))

bodies = [satellite, planet]
FIXED_DT = 1.0
accumulator = 0
gui = GUI()
pe = PE()
state = State(bodies)

v = pe.orbital_velocity(planet.mass, distance(planet.entity, satellite.entity))
satellite.velocity = Vec3(0, 0, v)

for body in state.bodies:
    if state.tracked_body is not body:
        offset = state.tracked_body.entity.position - body.entity.position
        body.entity.position = offset 
state.tracked_body.entity.position = Vec3(0,0,0)



def update():
    #! Should use keppler instead
    global accumulator
    accumulator += time.dt * state.timescale
    while accumulator >= FIXED_DT:
        pe.simulate_physics(state, FIXED_DT)
        accumulator -= FIXED_DT

    cam.position = state.tracked_body.entity.position
    gui.speed_text.text_setter(f'Speed: {(state.bodies[0].velocity.length() * 1000):.2f} m/s \n Time Scale: {state.timescale} \n Distance: {distance(state.bodies[1].entity, state.bodies[0].entity):.2f} km')
    



def input(key):
    if key == ',':
        state.decrease_step()
    if key == '.':
        state.increase_step()
    if key == "w":
        satellite.velocity += satellite.direction_prograde()
    if key == "s":
        satellite.velocity += satellite.direction_retrograde()
    if key == "1":
        satellite.set_direction(1)
    if key == "2":
        satellite.set_direction(2)
    if key == "3":
        satellite.set_direction(3)
    #if key == 'tab':
    #    state.change_tracked_body()


app.run() # type: ignore[attr-defined]

"""
FIXED_DT = 1.0
accumulator = 0

def update():
    global accumulator

    accumulator += time.dt * timescale

    while accumulator >= FIXED_DT:
        simulate_physics(FIXED_DT)
        accumulator -= FIXED_DT
"""