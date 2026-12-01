from state import State
from ursina import Vec3, distance
class PE:
    def __init__(self) -> None:
        self.G = 6.6743e-20

    def simulate_physics(self, state: State, fixed_dt):
        print("TODO::IMPLEMENT PHYSICS")
        return
        r = distance(planet.entity, satellite.entity)
        direction = (Vec3)(planet.entity.position - satellite.entity.position).normalized()
        a = direction * (G * planet.mass / r**2) * fixed_dt
        satellite.velocity += a
        satellite.update_pos(fixed_dt)

        for body in state.bodies:
            if state.tracked_body is not body:
                offset = state.tracked_body.entity.position
                body.entity.position -= offset
        state.tracked_body.entity.position = Vec3(0,0,0)

        gui.speed_text.text_setter(f'Speed: {(satellite.velocity.length() * 1000):.2f} m/s \n Time Scale: {state.timescale}')
        print(f'scale: {state.timescale}, velocity: {satellite.velocity}, velocity total: {satellite.velocity.length()}, distance: {r}')
        state.tick += 1
        if state.tick % 10 == 0:
            state.tick = 0
        cam.position = state.tracked_body.entity.position

    def orbital_velocity(self, central_mass, orbital_radius):
        return (self.G * central_mass / orbital_radius) ** 0.5