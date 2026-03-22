class point():
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __add__(self,other):
        besan=self.x+other.x
        motichoor=self.y+other.y
        return point(besan,motichoor)
    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
p1=point(2,5)
p2=point(3,8)
print(p1+p2)