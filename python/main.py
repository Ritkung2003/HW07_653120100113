from geometry.Circle import Circle
from geometry.Cylinder import Cylinder
from geometry.Rectangle import Rectangle

cir1 = Circle()
print(cir1.cir_info())
cir1.Radius = 6.0
print(cir1.cir_info())

cy1 = Cylinder()
print(cy1.cylinder_info())
cy1.Radius = 3.0
cy1.Length = 5.0
print(cy1.cylinder_info())

rec1 = Rectangle()
print(rec1.rec_info())
rec1.Width = 6.0
rec1.Height = 4.0
print(rec1.rec_info())