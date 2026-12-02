from ursina import Entity, Vec3, distance
from ursina.shaders.lit_with_shadows_shader import lit_with_shadows_shader
from ursina import color
class Body:
    def __init__(self, entity: Entity, parent: "Body", mass: float, velocity: Vec3 = Vec3(0,0,0)) -> None:
        self.entity = entity
        self.mass = mass
        self.radius = entity.scale_x_getter() / 2
        self.parent: Body = parent
        self.velocity = velocity
        if self.parent is None:
            self.parent = self
            #yz for 180
        else:
            self.entity.children_setter([Entity(position=Vec3(60,0,0), model='sphere', color=color.blue, shader=lit_with_shadows_shader, scale=20)])
            self.child = self.entity.children_getter()[0]

    def direction_prograde(self) -> Vec3:
        return self.velocity.normalized()
    
    def direction_retrograde(self) -> Vec3:
        return -self.direction_prograde()

    # its actually radial not normal
    # and use cross product instead
    def direction_normal(self) -> Vec3:
        return (Vec3)(self.parent.entity.position - self.entity.position).normalized()
    
    def direction_antinormal(self) -> Vec3:
        return -self.direction_normal()

    #-x -y
    def direction_radial(self) -> Vec3:
        prograde = self.direction_prograde()
        return Vec3( prograde.x,
                     prograde.z,
                    -prograde.y)

    def direction_antiradial(self) -> Vec3:
        return -self.direction_radial()

    def get_altitude(self) -> float:
        return distance(self.parent.entity, self.entity)
    
    def update_pos(self, dt):
        self.entity.position += self.velocity * dt
        self.child.position = self.direction_radial() * 60