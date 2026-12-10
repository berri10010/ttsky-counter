/*
 * Copyright (c) 2026 Hussein Berri
 * SPDX-License-Identifier: Apache-2.0
 *
 * ECE 5960 Assignment 22: 4 bit up counter with enable (Verilog to Digital
 * Chip Introductory Lab Manual Part 2, Lab 6) inside the Tiny Tapeout wrapper.
 */

`default_nettype none

module tt_um_berri10010_counter (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  // Only enable comes from the pins. clk and rst_n are provided by Tiny Tapeout.
  // ena is not used as the counter enable; it is only high when the design is powered.
  wire enable = ui_in[0];

  // Make the output a register
  reg [3:0] counter_out;

  always @(posedge clk) begin : COUNTER  // Block Name
    // At every rising edge of the clock, check if reset is active (rst_n low).
    // If active, load the counter output with 4'b0000.
    if (rst_n == 1'b0) begin
      counter_out <= 4'b0000;
    end
    // If enable is active, then increment the counter (15 wraps to 0)
    else if (enable == 1'b1) begin
      counter_out <= counter_out + 1;
    end
  end

  // All output pins must be assigned. If not used, assign to 0.
  assign uo_out[3:0] = counter_out;
  assign uo_out[7:4] = 4'b0;
  assign uio_out = 0;
  assign uio_oe  = 0;

  // List all unused inputs to prevent warnings
  wire _unused = &{ena, ui_in[7:1], uio_in, 1'b0};

endmodule
