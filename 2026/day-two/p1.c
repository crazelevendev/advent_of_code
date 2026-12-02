#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
	//char *input = "***REMOVED***";
	if (!(argc > 1)) {
		return 1;
	}
	// roygbv
	char *input = argv[1];
	unsigned long long result = 0;
	int refs[][6] = {
		{6, 5, 4, 3, 2, 1},
		{1, 6, 5, 4, 3, 2},
		{2, 1, 6, 5, 4, 3},
		{3, 2, 1, 6, 5, 4},
		{4, 3, 2, 1, 6, 5},
		{5, 4, 3, 2, 1, 6}
	};
	for (int i = 0; i < strlen(input); i++) {
		switch (input[i]) {
			case 'r':
//				if (!result) {
//					result += 6;
//					break;
//				}
				result += refs[0][result % 6];
				break;
			case 'o':
//				if (!result) {
//					result += 1;
//					break;
//				}
				result += refs[1][result % 6];
				break;
			case 'y':
//				if (!result) {
//					result += 2;
//					break;
//				}
				result += refs[2][result % 6];
				break;
			case 'g':
//				if (!result) {
//					result += 3;
//					break;
//				}
				result += refs[3][result % 6];
				break;
			case 'b':
//				if (!result) {
//					result += 4;
//					break;
//				}
				result += refs[4][result % 6];
				break;
			case 'v':
//				if (!result) {
//					result += 5;
//					break;
//				}
				result += refs[5][result % 6];
				break;
			default:
				break;
		}
	}
	printf("%zu\n", result);
}
