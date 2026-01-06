
#include "convnet.h"
#include "nn.h"
#include "nn_math.h"
#include <stdio.h>   // íŒŒì¼ ìƒë‹¨ì— ì—†ìœ¼ë©´ ì¶”ê°€


//DLLIMPORT 
void run_convnet(const int *x, unsigned int *class_indices)
{
    int out_conv1[BATCH_SIZE*C1*H1_conv*W1_conv];
    conv2d_layer(x, layer_1_weight, out_conv1, layer_1_s_x, layer_1_s_w_inv, layer_1_s_x_inv,
                 BATCH_SIZE, C0, C1, H1, W1, H1_conv, W1_conv,
                 5, 5,  1, 1); // LeRU ï¿½ï¿½ï¿½ï¿½ 
                 
//    printf("=== C Code L1 Output (First 10) ===\n");
//    int i; // º¯¼ö¸¦ ¸ÕÀú ¼±¾ğ
//	for (i = 0; i < 145; i++) { // ¿©±â¼­´Â 'int'¸¦ »®´Ï´Ù
//	    printf("%d\n", out_conv1[i]);
//	}
//    printf("===================================\n");
//    {
//    	int i;
//    	for(i = 0;i < BATCH_SIZE*C1*H1_conv*W1_conv; i++)
//    		printf("%d", out_conv1);
//	}

    int out_pool1[BATCH_SIZE*C1*H1_pool*W1_pool];
    pooling2d(out_conv1, out_pool1, BATCH_SIZE, C1, H1_conv, W1_conv, H1_pool, W1_pool, 2, 2,  2, 2);
    
    printf("=== C Code max1 Output (144) ===\n");
    int i; // º¯¼ö¸¦ ¸ÕÀú ¼±¾ğ
	for (i = 0; i < 144; i++) { // ¿©±â¼­´Â 'int'¸¦ »®´Ï´Ù
	    printf("%d\n", out_pool1[i]);
	}
    printf("===================================\n");
    
    int out_conv2[BATCH_SIZE*C2*H2_conv*W2_conv];
    conv2d_layer(out_pool1, layer_2_weight, out_conv2, layer_2_s_x, layer_2_s_w_inv, layer_2_s_x_inv,
                 BATCH_SIZE, C1, C2, H1_pool, W1_pool, H2_conv, W2_conv,
                 5, 5,  1, 1); // LeRU ï¿½ï¿½ï¿½ï¿½ 

    int out_pool2[BATCH_SIZE*C2*H2_pool*W2_pool];
    pooling2d(out_conv2, out_pool2, BATCH_SIZE, C2, H2_conv, W2_conv, H2_pool, W2_pool, 2, 2,  2, 2);


    int output[BATCH_SIZE*OUTPUT_DIM];
    linear_layer(out_pool2, layer_3_weight, output, layer_3_s_x,
                  layer_3_s_w_inv, layer_3_s_x_inv,
                  BATCH_SIZE, C2*H2_pool*W2_pool, OUTPUT_DIM, 0);

    argmax_over_cols(output, class_indices, BATCH_SIZE, OUTPUT_DIM);
}
