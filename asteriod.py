import circle_shape , pygame , constants


class Asteriod(circle_shape.CircleShape):
    containers = None 
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        
    def draw(self, screen):
        pygame.circle.draw(screen , 2 , 2 , 2)
        
    def update(self, dt):
        self.postion += (self.velocity * dt)
        
    
        