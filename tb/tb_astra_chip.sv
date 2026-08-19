`timescale 1ns/1ps
module tb_astra_chip;
    logic clk_i = 1'b0;
    logic rst_ni = 1'b0;
    logic [15:0] imem_addr;
    logic [15:0] imem_rdata;
    logic [15:0] dmem_addr, dmem_wdata, dmem_rdata;
    logic dmem_we;
    logic [7:0] gpio;
    logic uart_tx;
    logic halt;
    logic [15:0] imem [0:255];
    logic [15:0] dmem [0:255];
    integer cycles;
    integer i;

    always #5 clk_i = ~clk_i;
    assign imem_rdata = imem[imem_addr[7:0]];
    assign dmem_rdata = dmem[dmem_addr[7:0]];

    always_ff @(posedge clk_i) begin
        if (dmem_we)
            dmem[dmem_addr[7:0]] <= dmem_wdata;
    end

    astra_chip #(.UART_CLKS_PER_BIT(4)) dut (
        .clk_i(clk_i), .rst_ni(rst_ni),
        .imem_addr_o(imem_addr), .imem_rdata_i(imem_rdata),
        .ext_dmem_addr_o(dmem_addr), .ext_dmem_wdata_o(dmem_wdata),
        .ext_dmem_we_o(dmem_we), .ext_dmem_rdata_i(dmem_rdata),
        .gpio_o(gpio), .uart_tx_o(uart_tx), .halt_o(halt)
    );

    initial begin
        for (i=0; i<256; i=i+1) begin
            imem[i] = 16'h0000;
            dmem[i] = 16'h0000;
        end
        $readmemh("build/demo.hex", imem);
        $dumpfile("build/astra_chip.vcd");
        $dumpvars(0, tb_astra_chip);
        repeat (4) @(posedge clk_i);
        rst_ni <= 1'b1;

        cycles = 0;
        while (!halt && cycles < 200) begin
            @(posedge clk_i);
            cycles = cycles + 1;
        end

        if (!halt) $fatal(1, "TIMEOUT: core did not halt");
        if (dmem[0] !== 16'd6) $fatal(1, "DMEM[0] expected 6, got %0d", dmem[0]);
        if (dmem[1] !== 16'd42) $fatal(1, "DMEM[1] expected 42, got %0d", dmem[1]);
        $display("PASS: cycles=%0d dmem[0]=%0d dmem[1]=%0d", cycles, dmem[0], dmem[1]);
        $finish;
    end
endmodule
