from state import State
from body import Body
from ursina import Vec3, distance
class PE:
    def __init__(self) -> None:
        print("Using hardcoded bodies!!")
        self.G = 6.6743e-20

    def simulate_physics(self, state: State, fixed_dt):
        #r = distance(state.bodies[1].entity, state.bodies[0].entity)
        #direction = (Vec3)(state.bodies[1].entity.position - state.bodies[0].entity.position).normalized()
        #a = direction * (self.G * state.bodies[1].mass / r**2) * fixed_dt
        #state.bodies[0].velocity += a
        #state.bodies[0].update_pos(fixed_dt)
        a = state.bodies[0].direction_radial_in() * (self.G * state.bodies[1].mass / state.bodies[0].get_altitude()**2) * fixed_dt
        state.bodies[0].velocity += a
        state.bodies[0].update_pos(fixed_dt)

        for body in state.bodies:
            if state.tracked_body is not body:
                offset = state.tracked_body.entity.position
                body.entity.position -= offset
        state.tracked_body.entity.position = Vec3(0,0,0)





    def orbital_velocity(self, central_mass, orbital_radius):
        return (self.G * central_mass / orbital_radius) ** 0.5