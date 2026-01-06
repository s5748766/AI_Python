#include "nn.h"
#include "nn_math.h"

void linear_layer(const int *x, const int8_t *w, int *output, const int x_scale_factor,
                  const int *w_scale_factor_inv, const int x_scale_factor_inv,
                  const unsigned int  N, const unsigned int  K, const unsigned int  M,
                  const unsigned int  hidden_layer)
{
    int8_t x_q[N * K];
    quantize(x, x_q, x_scale_factor, x_scale_factor_inv,  N*K); //양자화 -> nn_math.c

    mat_mult(x_q, w, output, N, K, M);

    dequantize_per_row(output, w_scale_factor_inv, x_scale_factor_inv, N, M); //역양자화 -> nn_math.c

    if (hidden_layer)
        relu(output, N*M);
    
}

void conv2d_layer(const int *x, const int8_t *w,int *output, const int x_scale_factor, const int *w_scale_factor_inv, const int x_scale_factor_inv,
                  const unsigned int N, const unsigned int C_in, const unsigned int C_out, const int H, const int W,
                  const int H_conv, const int W_conv, const int k_size_h, const int k_size_w,  const int stride_h, const int stride_w)
{
    int8_t x_q[N*C_in*H*W];

    quantize(x, x_q, x_scale_factor, x_scale_factor_inv, N * C_in * H * W); //양자화 -> nn_math.c
    // x = 실수화된 fixed-point
	// x_q = 양자화된 8비트 정수
	// x_scale_factor = 양자화 스케일 팩터
	// x_scale_factor_inv = 양자화 역스케일 팩터
	// N = 배치 크기
	// C_in = 입력 채널 수
	// H = 입력 높이
	// W = 입력 너비
	// N * C_in * H * W = 전체 입력 텐서 크기

    conv2d(x_q, w, output, N, C_in, C_out, H, W, H_conv, W_conv,
            k_size_h, k_size_w,  stride_h, stride_w);
    // x_q = 양자화된 8비트 정수
    // w = 양자화된 8비트 정수
	// output = 출력 텐서 (정수형)
	// N = 배치 크기
	// C_in = 입력 채널 수
	// C_out = 출력 채널 수
	// H = 입력 높이
	// W = 입력 너비
	// H_conv = 출력 높이
	// W_conv = 출력 너비
	// k_size_h = 커널 높이
	// k_size_w = 커널 너비
	// stride_h = 수직 스트라이드
	// stride_w = 수평 스트라이드
        
    dequantize_per_channel(output, w_scale_factor_inv, x_scale_factor_inv, N, C_out, H_conv*W_conv); //역양자화 -> nn_math.c

    relu(output, N*C_out*H_conv*W_conv);


}

