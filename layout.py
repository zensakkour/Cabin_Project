from config import *

closed_x_min = -CLOSED_WIDTH / 2
closed_x_max =  CLOSED_WIDTH / 2
closed_y_min = -CLOSED_LENGTH / 2
closed_y_max =  CLOSED_LENGTH / 2

open_x_max = closed_x_min
open_x_min = open_x_max - OPEN_WIDTH
open_y_min = closed_y_min
open_y_max = closed_y_max

# L wing pushed left. The inserted open cell remains between the L and the cabin.
l_x_min = open_x_min
l_x_max = open_x_min + L_ARM_WIDTH
l_y_min = open_y_min - L_ARM_LENGTH
l_y_max = open_y_min

z_floor = JOIST_HEIGHT + FLOOR_THICKNESS if BUILD_INTERIOR_FLOORING else 0.0
z_closed_wall_min = z_floor
z_closed_wall_max = z_floor + WALL_HEIGHT
z_open_wall_min = 0.0
z_open_wall_max = z_open_wall_min + WALL_HEIGHT
z_wall_min = z_closed_wall_min
z_wall_max = z_closed_wall_max
