class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    
    def sum(self,p):
        return Point((self.x + p.x), (self.y + p.y))
    
p1= Point(3,5)
p2= Point(2,7)

p=p1.sum(p2) # Returns a new point which is sum of p1 and p2

