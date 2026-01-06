`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 2025/05/18 22:54:16
// Design Name: 
// Module Name: quantize_tb_2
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


module quantize_tb_2(

    );
    
    reg signed [31:0] tensor_in;
	wire signed [7:0] tensor_q;
	reg signed [31:0] scale_factor;
	reg signed [31:0] scale_factor_inv;
	
	quantize q0(tensor_in, tensor_q, scale_factor, scale_factor_inv);
	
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
