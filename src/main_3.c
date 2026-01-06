#include <stdio.h>
#include "test_data.h"
#include "mlp.h"

int main() {
	int i;
	int acc=0;
	for(i=0;i<10000;i++) {
		unsigned int pred;
		run_mlp(xs[i], 1, &pred);
		//printf("%d\n", pred);
		if(ys[i]==pred) acc++;
	}
	printf("acc:%d\n", acc);
	printf("Accuracy: %.2f%%\n", acc/10000.0*100);
}
