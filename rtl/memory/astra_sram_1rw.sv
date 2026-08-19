// Technology-independent 1RW memory model/wrapper.
// For ASIC implementation, replace/bind this module to the foundry/OpenRAM macro view.
module astra_sram_1rw #(
    parameter int ADDR_W = 8,
    parameter int DATA_W = 16
) (
    input  logic                  clk_i,
    input  logic                  cs_i,
    input  logic                  we_i,
    input  logic [ADDR_W-1:0]     addr_i,
    input  logic [DATA_W-1:0]     wdata_i,
    output logic [DATA_W-1:0]     rdata_o
);
    logic [DATA_W-1:0] mem [0:(1<<ADDR_W)-1];
    always_ff @(posedge clk_i) begin
        if (cs_i) begin
            if (we_i) mem[addr_i] <= wdata_i;
            rdata_o <= mem[addr_i];
        end
    end
endmodule
