import sys, os

def prepare_input(input_file: str) -> List:
	input = open(input_file)
	input = input.read().split('\n')
	input.remove('')
	return input
def main(input_file: str) -> None:
	input = prepare_input(input_file)
	number_of_squares = process_input(input)
	print(number_of_squares)
def print_input(input: List) -> None:
	for i in range(len(input)):
		print(input[i])
def process_input(input: List) -> int:
	result = 0
	for y in range(len(input)):
		for x in range(len(input[y])):
			if input[y][x] == '#':
				pound_signs_in_col = []
				pound_signs_in_row = []
				for i in range(y + 1, len(input)):
					if input[i][x] == '#':
						pound_signs_in_col.append(i)
				for j in range(x + 1, len(input[y])):
					if input[y][j] == '#':
						pound_signs_in_row.append(j)
				for element in pound_signs_in_col:
					for prospect in pound_signs_in_row:
						if input[element][prospect] == '#':
							if (element - y == prospect - x):
								result += 1
	return result

if __name__ == '__main__':
	try:
		if os.path.exists(sys.argv[1]):
			try:
				if sys.argv[2] == "showinput":
					print_input(prepare_input(sys.argv[1]))
					exit(0)
				else:
					main(sys.argv[1])
			except IndexError:
				main(sys.argv[1])
		else:
			print(f"Arg 1 : \"{sys.argv[1]}\" is not a valid path")
			exit(1)
	except IndexError:
		print("Arg 1 is not set")
		exit(1)
