from layout import z_floor, z_wall_min

window_w = 0.82
window_h = 1.00
window_z = z_floor + 1.30
window_x1 = -window_w / 2
window_x2 =  window_w / 2
window_z1 = window_z - window_h / 2
window_z2 = window_z + window_h / 2

door_w = 0.80
door_h = 1.95
door_y_center = -0.40
door_y1 = door_y_center - door_w / 2
door_y2 = door_y_center + door_w / 2
door_z1 = z_wall_min
door_z2 = z_wall_min + door_h
