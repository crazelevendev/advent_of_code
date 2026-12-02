import sys
import subprocess

def main():
	order = {'r':1,'v':2,'b':3,'g':4,'y':5,'o':6}
	if sys.argv[1]:
		input = sys.argv[1]
	else:
		return 1
	input="".join(sorted(input, key=lambda item:order.get(item)))
	result = subprocess.run(["./p1", input], capture_output=True, text=True)
#	print(input)
	print(result.stdout)

if __name__ == "__main__":
	main()
