from body import Body

class State:
    def __init__(self, bodies: list) -> None:
        self.tracked_body: Body = bodies[0]
        self.tracked_body_id = 0
        self.bodies: list[Body] = bodies
        self.tick = 0
        self.scale = 1
        self.step = [1,20,50,100,500,1000, 5000, 10000, 100000, 1000000]
        self.timescale = 1
    def change_tracked_body(self):
        #todo: use offset from previous tracked body and apply it to all bodies
        #      to shift the whole system around the new body
        self.tracked_body_id = (self.tracked_body_id + 1) % len(self.bodies)
        self.tracked_body = self.bodies[self.tracked_body_id]
    def increase_step(self):
        if self.scale >= len(self.step) - 1:
            return
        self.scale = self.scale + 1 
        self.timescale = self.step[self.scale]
        
    def decrease_step(self):
        self.scale = (self.scale - 1)
        if self.scale < 0:
            self.scale = 0
        self.timescale = self.step[self.scale]