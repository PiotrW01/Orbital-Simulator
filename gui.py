from ursina import Text, Vec2
class GUI:
    def __init__(self) -> None:
        self.speed_text = Text("0", origin=(0.5,0.0))
        self.speed_text.position_setter(Vec2(0,-0.35))