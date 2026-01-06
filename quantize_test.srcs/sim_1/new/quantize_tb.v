`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/05/18 08:56:02
// Design Name: 
// Module Name: quantize_tb
// Project Name: 
// Target Devices: 
// Tool Versions: 
// Description: 
// 
// Dependencies: 
// 
// Revision:
// Revision 0.01 - File Created
// Additional Comments:
// 
//////////////////////////////////////////////////////////////////////////////////

`define NUM_BITS 8
`define INT8_MAX_VALUE 127
`define FXP_VALUE 16
`define ROUND_CONST (1 << (`FXP_VALUE - 1))

module quantize_tb(

    );
    
    reg signed [31:0] tensor_in;
	wire signed [7:0] tensor_q;
	reg signed [31:0] scale_factor;
	reg signed [31:0] scale_factor_inv;
	
	wire signed [31:0] tensor_int, tensor_frac, scale_factor_int, scale_factor_frac;
	wire signed [31:0] hh32, hl32, lh32, ll32;
	wire signed [31:0] hl_lh, ll32_round;
	wire signed [31:0] hl_lh_ll;
	wire signed [31:0] hl_lh_ll_round;
	wire signed [31:0] rounded_value;
	wire signed [31:0] alpha;
	
	assign tensor_int = (tensor_in + `ROUND_CONST) >>> `FXP_VALUE;
	assign tensor_frac=tensor_in - (tensor_int <<< `FXP_VALUE);
	
	assign scale_factor_int=(scale_factor + `ROUND_CONST) >>> `FXP_VALUE;
    assign scale_factor_frac=scale_factor - (scale_factor_int <<< `FXP_VALUE);
    
    assign hh32=tensor_int*scale_factor_int;
    assign hl32=tensor_int*scale_factor_frac;
    assign lh32=tensor_frac*scale_factor_int;
    assign ll32=tensor_frac*scale_factor_frac;
    
    assign hl_lh = hl32 + lh32;	
	assign ll32_round=(ll32 + `ROUND_CONST) >>> `FXP_VALUE;
	assign hl_lh_ll=hl_lh + ll32_round;
	assign hl_lh_ll_round=(hl_lh_ll + `ROUND_CONST) >>> `FXP_VALUE;
	assign rounded_value=hh32+hl_lh_ll_round;
	
	assign alpha=`INT8_MAX_VALUE*scale_factor_inv;
	
	assign tensor_q = (tensor_int>alpha)?`INT8_MAX_VALUE:
	                  (tensor_int<-alpha)?-`INT8_MAX_VALUE:rounded_value[7:0];
	        
	initial 
	begin 
        #10 tensor_in=683436      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:55  
        #10 tensor_in=227670      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:18  
        #10 tensor_in=97994       ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:8   
        #10 tensor_in=454172      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:37  
        #10 tensor_in=245458      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:20  
        #10 tensor_in=434928      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:35  
        #10 tensor_in=358440      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:29  
        #10 tensor_in=530662      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:43  
        #10 tensor_in=66903       ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:5   
        #10 tensor_in=336168      ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:27  
        #10 tensor_in=0           ; scale_factor=348511      ; scale_factor_inv=12324       ; // x_q:0  
	end	
	
    	  
endmodule
