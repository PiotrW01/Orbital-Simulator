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
        self.dir = 1
        if self.parent is None:
            self.parent = self
            #yz for 180
        else:
            self.entity.children_setter([Entity(position=Vec3(60,0,0), model='sphere', color=color.blue, shader=lit_with_shadows_shader, scale=20),
                                         Entity(position=Vec3(-60,0,0), model='sphere', color=color.brown, shader=lit_with_shadows_shader, scale=20)])
            self.child = self.entity.children_getter()[0]
            self.child2 = self.entity.children_getter()[1]

    def direction_prograde(self) -> Vec3:
        return self.velocity.normalized()
    
    def direction_retrograde(self) -> Vec3:
        return -self.direction_prograde()

    def direction_normal(self) -> Vec3:
        from_center = (Vec3)(self.parent.entity.position - self.entity.position).normalized()
        return from_center.cross(self.direction_prograde()).normalized()
    
    def direction_anti_normal(self) -> Vec3:
        return -self.direction_normal()

    def direction_radial_in(self) -> Vec3:
        return self.direction_prograde().cross(self.direction_normal()).normalized()

    def direction_radial_out(self) -> Vec3:
        return -self.direction_radial_in()

    def get_altitude(self) -> float:
        return distance(self.parent.entity, self.entity)

    def set_direction(self, i):
        self.dir = i
        match self.dir:
            case 1:
                self.child.position = self.direction_prograde() * 60
                self.child2.position = self.direction_retrograde() * 60
            case 2:
                self.child.position = self.direction_radial_in() * 60
                self.child2.position = self.direction_radial_out() * 60
            case 3:
                self.child.position = self.direction_normal() * 60
                self.child2.position = self.direction_anti_normal() * 60
    
    def update_pos(self, dt):
        self.entity.position += self.velocity * dt
        match self.dir:
            case 1:
                self.child.position = self.direction_prograde() * 60
                self.child2.position = self.direction_retrograde() * 60
            case 2:
                self.child.position = self.direction_radial_in() * 60
                self.child2.position = self.direction_radial_out() * 60
            case 3:
                self.child.position = self.direction_normal() * 60
                self.child2.position = self.direction_anti_normal() * 60