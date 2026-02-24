import pygame
import math

def point_in_triangle(point, triangle):
    """
    Check if a point is inside a triangle using barycentric coordinates.
    
    Args:
        point: pygame.Vector2 - The point to test
        triangle: list of 3 pygame.Vector2 - The triangle vertices [a, b, c]
    
    Returns:
        bool: True if point is inside triangle
    """
    a, b, c = triangle
    
    # Calculate vectors
    v0 = c - a
    v1 = b - a
    v2 = point - a
    
    # Calculate dot products
    dot00 = v0.dot(v0)
    dot01 = v0.dot(v1)
    dot02 = v0.dot(v2)
    dot11 = v1.dot(v1)
    dot12 = v1.dot(v2)
    
    # Calculate barycentric coordinates
    inv_denom = 1 / (dot00 * dot11 - dot01 * dot01)
    u = (dot11 * dot02 - dot01 * dot12) * inv_denom
    v = (dot00 * dot12 - dot01 * dot02) * inv_denom
    
    # Check if point is in triangle
    return (u >= 0) and (v >= 0) and (u + v <= 1)

def circle_triangle_collision(circle_center, circle_radius, triangle):
    """
    Check collision between a circle and a triangle.
    
    Args:
        circle_center: pygame.Vector2 - Center of the circle
        circle_radius: float - Radius of the circle
        triangle: list of 3 pygame.Vector2 - Triangle vertices
    
    Returns:
        bool: True if collision detected
    """
    # Check if circle center is inside triangle
    if point_in_triangle(circle_center, triangle):
        return True
    
    # Check if circle intersects any edge of the triangle
    for i in range(3):
        edge_start = triangle[i]
        edge_end = triangle[(i + 1) % 3]
        
        if circle_line_collision(circle_center, circle_radius, edge_start, edge_end):
            return True
    
    return False

def circle_line_collision(circle_center, circle_radius, line_start, line_end):
    """
    Check collision between a circle and a line segment.
    
    Args:
        circle_center: pygame.Vector2 - Center of the circle
        circle_radius: float - Radius of the circle
        line_start: pygame.Vector2 - Start point of line segment
        line_end: pygame.Vector2 - End point of line segment
    
    Returns:
        bool: True if collision detected
    """
    # Vector from line start to line end
    line_vec = line_end - line_start
    line_length_sq = line_vec.length_squared()
    
    if line_length_sq == 0:
        # Line is actually a point
        return circle_center.distance_to(line_start) <= circle_radius
    
    # Vector from line start to circle center
    to_circle = circle_center - line_start
    
    # Project circle center onto line
    t = max(0, min(1, to_circle.dot(line_vec) / line_length_sq))
    
    # Find closest point on line segment
    closest_point = line_start + t * line_vec
    
    # Check distance from circle center to closest point
    distance = circle_center.distance_to(closest_point)
    return distance <= circle_radius

def triangle_triangle_collision(triangle1, triangle2):
    """
    Check collision between two triangles using separating axis theorem.
    
    Args:
        triangle1: list of 3 pygame.Vector2 - First triangle vertices
        triangle2: list of 3 pygame.Vector2 - Second triangle vertices
    
    Returns:
        bool: True if collision detected
    """
    # Check if any vertex of triangle1 is inside triangle2
    for vertex in triangle1:
        if point_in_triangle(vertex, triangle2):
            return True
    
    # Check if any vertex of triangle2 is inside triangle1
    for vertex in triangle2:
        if point_in_triangle(vertex, triangle1):
            return True
    
    # Check edge intersections
    for i in range(3):
        for j in range(3):
            if line_segments_intersect(
                triangle1[i], triangle1[(i + 1) % 3],
                triangle2[j], triangle2[(j + 1) % 3]
            ):
                return True
    
    return False

def line_segments_intersect(p1, q1, p2, q2):
    """
    Check if two line segments intersect.
    
    Args:
        p1, q1: pygame.Vector2 - First line segment endpoints
        p2, q2: pygame.Vector2 - Second line segment endpoints
    
    Returns:
        bool: True if line segments intersect
    """
    def orientation(p, q, r):
        """Find orientation of ordered triplet (p, q, r)"""
        val = (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y)
        if val == 0:
            return 0  # Collinear
        return 1 if val > 0 else 2  # Clockwise or Counterclockwise
    
    def on_segment(p, q, r):
        """Check if point q lies on segment pr"""
        return (q.x <= max(p.x, r.x) and q.x >= min(p.x, r.x) and
                q.y <= max(p.y, r.y) and q.y >= min(p.y, r.y))
    
    o1 = orientation(p1, q1, p2)
    o2 = orientation(p1, q1, q2)
    o3 = orientation(p2, q2, p1)
    o4 = orientation(p2, q2, q1)
    
    # General case
    if o1 != o2 and o3 != o4:
        return True
    
    # Special cases
    if (o1 == 0 and on_segment(p1, p2, q1)) or \
       (o2 == 0 and on_segment(p1, q2, q1)) or \
       (o3 == 0 and on_segment(p2, p1, q2)) or \
       (o4 == 0 and on_segment(p2, q1, q2)):
        return True
    
    return False