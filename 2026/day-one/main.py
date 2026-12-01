import sys
import os

def create_dict(input_file: str) -> Dict:
	input = []
	dic = {}
	with open(input_file) as file:
		input = file.read().split("\n")
	for element in input:
		if element in dic:
			dic[element] += 1;
		else:
			dic[element] = 1
	dic.pop('')
	return dic

def sort_dict(input_dict: Dict, order: str) -> Dict:
	if order == "asc":
		return dict(sorted(input_dict.items(), key=lambda item:item[1], reverse=False))
	elif order == "dsc":
		return dict(sorted(input_dict.items(), key=lambda item:item[1], reverse=True))
	else:
		printf(f"No order given, giving back original Dict")
		return input_dict

def multiply_n_first(input_dict: Dict, n: int) -> int:
	result = 0
	x = list(input_dict.items())
	for i in range(n):
		if i == 0:
			result += int(x[i][0])
		else:
			result *= int(x[i][0])
	return result

if __name__ == '__main__':
	allowed_arg2 = ("asc", "dsc")
	if os.path.exists(sys.argv[1]) and (sys.argv[2] in allowed_arg2):
		dic = create_dict("input.txt")
		sorted = sort_dict(dic, sys.argv[2])
		result = multiply_n_first(sorted, 3)
		print(result)
	else:
		print("Usage : ./main.py \"<input_file>\" \"<asc/dsc>\"")
