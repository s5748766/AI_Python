#include <stdio.h>
#include "test_data_100.h"
#include "convnet.h"

int main() {
	int i;
	int acc=0;
	for(i=0;i<100;i++) {
		unsigned int pred;
		run_convnet(xs[i], &pred);
		if(ys[i]==pred) acc++;
	}
	printf("acc:%d\n", acc);
	printf("Accuracy: %.2f%%\n", acc/100.0*100);
}
