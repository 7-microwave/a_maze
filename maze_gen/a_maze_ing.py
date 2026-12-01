

class grid:

	def __init__(self, width, length):
		self._length = length
		self._width = width
		self._grid = ""
		self._start_pos = [0, 0]

	def remove_wall(self, string, index, option):
		to_change = int(string[index:index + 1], 16)
		if option == "n":
			changed = to_change ^ (1 << 0)
		if option == "s":
			changed = to_change ^ (1 << 2)
		if option == "w":
			changed = to_change ^ (1 << 3)
		if option == "e":
			changed = to_change ^ (1 << 1)
		return (string[:index] + hex(changed)[2:] + string[index + 1:] )

	def create_grid(self):
		for i in range(self._width):
			for i in range(self._length):
				self._grid = self._grid + str(hex(15)[2:])
		self._grid = self._grid

	def set_start(start: list[int, int]):
		self_start_pos = start

	def print_grid(self):
		set_newline = self._width
		result = "\n".join(self._grid[i:i + set_newline] for i in range(0, len(self._grid), set_newline))
		print(result)

	def set_cell(self, pos: list, option):
		x = pos[0]
		y = pos[1]

		index = (x - 1) + ((y - 1) * self._width)
		self._grid = self.remove_wall(self._grid, index, option)


def main():


	grid_obj = grid(5, 5)

	grid_obj.create_grid()
	grid_obj.print_grid()
	grid_obj.set_cell([1, 1], "n")
	grid_obj.set_cell([1, 1], "s")
	grid_obj.set_cell([1, 1], "e")
	grid_obj.set_cell([1, 1], "w")
	grid_obj.set_cell([1, 1], "w")
	grid_obj.set_cell([1, 1], "n")
	grid_obj.set_cell([1, 1], "n")
	grid_obj.set_cell([1, 1], "e")
	grid_obj.set_cell([1, 1], "s")
	
	print()
	grid_obj.print_grid()


if __name__ == "__main__":
	main()
	#stri = "STRING"
	#print(stri)
	#stri = stri[:2] + hex(0)[2:] + stri[1 + 2:]
	#print(stri)
	
