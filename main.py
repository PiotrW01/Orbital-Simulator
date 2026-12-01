from ursina import *
from ursina.shaders.lit_with_shadows_shader import lit_with_shadows_shader
app = Ursina()
cam = EditorCamera()
DirectionalLight().look_at(Vec3(1, -1, -1))
G = 6.6743e-20
threshold = 1000
camera.clip_plane_far = 100000000
camera.clip_plane_near = 0.1
camera.fov = 60

def orbital_velocity(central_mass, orbital_radius):
    return (G * central_mass / orbital_radius) ** 0.5

class Body:
    def __init__(self, entity: Entity, mass: float, velocity: Vec3 = Vec3(0,0,0)) -> None:
        self.entity = entity
        self.mass = mass
        self.velocity = velocity
        self.radius = entity.scale_x_getter() / 2
    def update_pos(self, dt):
        self.entity.position += self.velocity * dt

planet = Body(
    Entity(position=Vec3(0,0,0), model='sphere', color=color.orange, shader=lit_with_shadows_shader, scale=12742),
    mass=5.9722e24
)

height = planet.radius + 80000
satellite = Body(
    Entity(position=Vec3(height,0,0), model='sphere', color=color.red, shader=lit_with_shadows_shader, scale=50),
    mass=200
)

v = orbital_velocity(planet.mass, distance(planet.entity, satellite.entity))
satellite.velocity = Vec3(0, 0, v - 1.0)

class State:
    def __init__(self, bodies: list) -> None:
        self.tracked_body: Body = bodies[0]
        self.tracked_body_id = 0
        self.bodies = bodies
        self.tick = 0
        self.scale = 1
        self.step = [1,20,50,100,500,1000, 5000, 10000, 100000, 1000000]
        self.time_scale = 1
    def change_tracked_body(self):
        #todo: use offset from previous tracked body and apply it to all bodies
        #      to shift the whole system around the new body
        self.tracked_body_id = (self.tracked_body_id + 1) % len(bodies)
        self.tracked_body = self.bodies[self.tracked_body_id]
        camera.look_at(self.tracked_body.entity.position)
    def increase_step(self):
        if self.scale >= len(self.step) - 1:
            return
        self.scale = self.scale + 1 
        self.time_scale = self.step[self.scale]
        
    def decrease_step(self):
        self.scale = (self.scale - 1)
        if self.scale < 0:
            self.scale = 0
        self.time_scale = self.step[self.scale]
bodies = [satellite, planet]
state = State(bodies)

for body in state.bodies:
    if state.tracked_body is not body:
        offset = state.tracked_body.entity.position - body.entity.position
        body.entity.position = offset 
state.tracked_body.entity.position = Vec3(0,0,0)

def update():
    dt = time.dt * state.time_scale
    r = distance(planet.entity, satellite.entity)
    direction = (Vec3)(planet.entity.position - satellite.entity.position).normalized()
    a = direction * (G * planet.mass / r**2) * dt
    satellite.velocity += a
    satellite.update_pos(dt)

    for body in state.bodies:
        if state.tracked_body is not body:
            offset = state.tracked_body.entity.position
            body.entity.position -= offset
    state.tracked_body.entity.position = Vec3(0,0,0)

    state.tick += 1
    if state.tick % 10 == 0:
        print(f'scale: {state.time_scale}, velocity: {satellite.velocity}, velocity total: {satellite.velocity.length()}, distance: {r}')
        state.tick = 0
    cam.position = state.tracked_body.entity.position
    pass



def input(key):
    if key == ',':
        state.decrease_step()
    if key == '.':
        state.increase_step()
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