import math

circle_radius = float(input("Enter radius of circle: "))
rect_length = float(input("Enter length of rectangle: "))
rect_width = float(input("Enter width of rectangle: "))
square_side = float(input("Enter side of square: "))
tri_base = float(input("Enter base of triangle: "))
tri_height = float(input("Enter height of triangle: "))
side_a = float(input("Enter triangle side a: "))
side_b = float(input("Enter triangle side b: "))
side_c = float(input("Enter triangle side c: "))

circle_area = math.pi * math.pow(circle_radius, 2)
circle_circumference = 2 * math.pi * circle_radius

rectangle_area = rect_length * rect_width
rectangle_perimeter = 2 * (rect_length + rect_width)

square_area = square_side ** 2
square_perimeter = 4 * square_side

triangle_area_bh = 0.5 * tri_base * tri_height
semi_perimeter = (side_a + side_b + side_c) / 2
triangle_area_heron = math.sqrt(
    semi_perimeter
    * (semi_perimeter - side_a)
    * (semi_perimeter - side_b)
    * (semi_perimeter - side_c)
)

print("\n--- Area and Perimeter Results ---")
print(f"Circle    -> Area: {circle_area:.4f}, Circumference: {circle_circumference:.4f}")
print("Rectangle -> Area: {:.4f}, Perimeter: {:.4f}".format(rectangle_area, rectangle_perimeter))
print(f"Square    -> Area: {square_area:.4f}, Perimeter: {square_perimeter:.4f}")
print(f"Triangle (Base & Height) -> Area: {triangle_area_bh:.4f}")
print("Triangle (Heron Formula) -> Semi-perimeter: {:.4f}, Area: {:.4f}".format(
    semi_perimeter, triangle_area_heron
))
