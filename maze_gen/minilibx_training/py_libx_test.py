from pymlx import Mlx, Color
import math


class cell:
    def __init__(self, canvas, pos:list):
        self._pos = pos
        self._n = 1
        self._s = 1
        self._w = 1
        self._e = 1
        self._canvas = canvas

    def toggle_wall(self, wall):
        if wall == "n":
            self._n = self._n * -1
        if wall == "s":
            self._s = self._s * -1
        if wall == "w":
            self._w = self._w * -1
        if wall == "e":
            self._e = self._e * -1


    def draw_cell(self):
        x = self._pos[0]
        y = self._pos[1]
        cell_size = 50
        offset = int(cell_size / 2)

        with Mlx() as mlx:
            self._canvas.draw_rect(x + offset, y + offset, cell_size, cell_size, Color.BLUE)
            if self._n > 0 :
                self._canvas.draw_rect(x + offset, y + offset, cell_size, 5, Color.RED)
            if self._s > 0:
                self._canvas.draw_rect(x + offset, y + offset + cell_size - 5, cell_size, 5, Color.RED)
            if self._w > 0:
                self._canvas.draw_rect(x + offset, y + offset, 5, cell_size, Color.RED)
            if self._e > 0:
                self._canvas.draw_rect(x + + offset + cell_size - 5, y + offset, 5, cell_size, Color.RED)


class grid:


    def __init__(self, canvas, grid_size):
        self._cells: list[cell]
        self._canvas = canvas
        self._grid_size = grid_size
        self._cursor = [0, 0]
        self._remover = [0, 0]

    def create_grid(self):
        self._cells = []
        x = 0
        y = 0
        for i in range(self._grid_size[1]):
            for i in range(self._grid_size[0]):
                self._cells.append(cell(self._canvas, [x, y]))
                x = x + 50
            x = 0
            y = y + 50

    def draw_grid(self):
        fresh_cells = []
        index = 0
        x = 0
        y = 0
        for i in range(self._grid_size[1]):
            for i in range(self._grid_size[0]):
                fresh_cells.append(self._cells[index])
                index = index + 1
                x = x + 50
            x = 0
            y = y + 50
        [cell_object.draw_cell() for cell_object in fresh_cells]

    def change_cell(self, pos: list[int, int], option: str): # index starts at 0 here !!!
        index = pos[0] + (pos[1] * self._grid_size[1])
        self._cells[index].toggle_wall(option)

    def set_start_set_end(self, point: list[int, int]):
        index = point[0] + (point[1] * self._grid_size[1])
        center_x, center_y = self._cells[index]._pos[0], self._cells[index]._pos[1]
        self._canvas.draw_circle(center_x, center_y, int(50/4), Color.GREEN)

    def set_cursor_start(self, pos: list[int, int]):
        self._cursor = pos

    def set_teardown_start(self, pos: list[int, int]):
        self._remover = pos


    def move(self, direction):

        index = self._cursor[0] + (self._cursor[1] * self._grid_size[1])
        if direction == "e":
            self.teardown("e")
            self._canvas.draw_rect(self._cells[index]._pos[0], self._cells[index]._pos[1], 50, 10, Color.GREEN) # right  
            self._cursor[0] = self._cursor[0] + 1
        if direction == "s":
            self.teardown("s")
            self._canvas.draw_rect(self._cells[index]._pos[0], self._cells[index]._pos[1], 10, 50, Color.GREEN) # down
            self._cursor[1] = self._cursor[1] + 1
        if direction == "w":
            self.teardown("w")
            self._canvas.draw_rect(self._cells[index]._pos[0] - 50, self._cells[index]._pos[1], 50, 10, Color.GREEN) # left 
            self._cursor[0] = self._cursor[0] - 1
        if direction == "n":
            self.teardown("n")
            self._canvas.draw_rect(self._cells[index]._pos[0], self._cells[index]._pos[1] - 50, 10, 50, Color.GREEN) # up
            self._cursor[1] = self._cursor[1] - 1
        
    def teardown(self, direction):
        index = self._remover[0] + (self._remover[1] * self._grid_size[1])
        print(index)
        if direction == "e":
            self._remover[0] = self._remover[0] + 1
            self._cells[index].toggle_wall("e")
            self._cells[index].draw_cell()
            next_index = self._remover[0] + 1 + (self._remover[1] * self._grid_size[1])
            self._cells[next_index].toggle_wall("w")
            self._cells[next_index].draw_cell()
        if direction == "s":
            self._remover[1] = self._remover[1] + 1
            self._cells[index].toggle_wall("s")
            self._cells[index].draw_cell()
            next_index = self._remover[0] + (self._remover[1] * self._grid_size[1] + self._grid_size[1])
            self._cells[next_index].toggle_wall("n")
            self._cells[next_index].draw_cell()
        if direction == "w":
            self._remover[0] = self._remover[0] - 1
            self._cells[index].toggle_wall("w")
            self._cells[index].draw_cell()
            next_index = self._remover[0] - 1 + (self._remover[1] * self._grid_size[1])
            self._cells[next_index].draw_cell()
            self._cells[next_index].toggle_wall("e")
        if direction == "n":
            self._remover[1] = self._remover[1] - 1
            self._cells[index].toggle_wall("n")
            self._cells[index].draw_cell()
            next_index = self._remover[0] + (self._remover[1] * self._grid_size[1] - self._grid_size[1])
            self._cells[next_index].toggle_wall("s")
            self._cells[next_index].draw_cell()


with Mlx() as mlx:

    scale = 2
    window_x = 800 * scale
    window_y = 600 * scale
    win = mlx.new_window(window_x, window_y, "a_maze_ing !")
    img = mlx.new_image(window_x, window_y)
    img.draw_rect(0, 0, window_x, window_y, Color.WHITE)

    grid_obj = grid(img, [10,10])
    grid_obj.set_cursor_start([3, 3])
    grid_obj.set_teardown_start([3, 3])
    grid_obj.create_grid()
    grid_obj.draw_grid()
    grid_obj.set_start_set_end([3, 3])
    grid_obj.move("n")
    grid_obj.move("e")
    grid_obj.move("e")


    grid_obj.set_start_set_end([5, 2])

    win.put_image(img)
    win.on_close(mlx.loop_end)
    win.on_key(lambda key: mlx.loop_end() if key == 65307 else None)

    mlx.loop()