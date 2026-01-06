#include <stdio.h>
#include "test_data.h"
#include "convnet.h"

int main() {
	int i;
	int acc=0;
	for(i=0;i<10000;i++) {
		unsigned int pred;
		run_convnet(xs[i], &pred);
		if(ys[i]==pred) acc++;
	}
	printf("acc:%d\n", acc);
	printf("Accuracy: %.2f%%\n", acc/10000.0*100);
}
