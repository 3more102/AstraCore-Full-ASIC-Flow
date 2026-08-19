`timescale 1ns/1ps
module tb_astra_peripherals;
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
    logic seen_uart_start;

    always #5 clk_i = ~clk_i;
    assign imem_rdata = imem[imem_addr[7:0]];
    assign dmem_rdata = dmem[dmem_addr[7:0]];

    always_ff @(posedge clk_i) begin
        if (dmem_we)
            dmem[dmem_addr[7:0]] <= dmem_wdata;
        if (rst_ni && !uart_tx)
            seen_uart_start <= 1'b1;
    end

    astra_chip #(.UART_CLKS_PER_BIT(4)) dut (
        .clk_i(clk_i), .rst_ni(rst_ni),
        .imem_addr_o(imem_addr), .imem_rdata_i(imem_rdata),
        .ext_dmem_addr_o(dmem_addr), .ext_dmem_wdata_o(dmem_wdata),
        .ext_dmem_we_o(dmem_we), .ext_dmem_rdata_i(dmem_rdata),
        .gpio_o(gpio), .uart_tx_o(uart_tx), .halt_o(halt)
    );

    initial begin
        seen_uart_start = 1'b0;
        for (i=0; i<256; i=i+1) begin
            imem[i] = 16'h0000;
            dmem[i] = 16'h0000;
        end
        $readmemh("build/peripherals.hex", imem);
        $dumpfile("build/astra_peripherals.vcd");
        $dumpvars(0, tb_astra_peripherals);
        repeat (4) @(posedge clk_i);
        rst_ni <= 1'b1;

        cycles = 0;
        while (!halt && cycles < 200) begin
            @(posedge clk_i);
            cycles = cycles + 1;
        end
        if (!halt) $fatal(1, "TIMEOUT: peripheral test did not halt");
        if (gpio !== 8'd42) $fatal(1, "GPIO expected 42, got %0d", gpio);
        if (dmem[10] === 16'd0) $fatal(1, "timer sample was zero/unobserved");

        #15;
        if (!seen_uart_start) $fatal(1, "UART start bit was not observed");
        $display("PASS peripherals: GPIO=%0d timer_sample=%0d UART_start_seen=%0d", gpio, dmem[10], seen_uart_start);
        $finish;
    end
endmodule
