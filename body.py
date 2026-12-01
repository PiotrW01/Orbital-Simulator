from ursina import Entity
from ursina import Vec3
class Body:
    def __init__(self, entity: Entity, mass: float, velocity: Vec3 = Vec3(0,0,0)) -> None:
        self.entity = entity
        self.mass = mass
        self.velocity = velocity
        self.radius = entity.scale_x_getter() / 2
    def update_pos(self, dt):
        self.entity.position += self.velocity * dt