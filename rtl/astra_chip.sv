module astra_chip #(
    parameter integer UART_CLKS_PER_BIT = 16
) (
    input  logic        clk_i,
    input  logic        rst_ni,

    output logic [15:0] imem_addr_o,
    input  logic [15:0] imem_rdata_i,

    output logic [15:0] ext_dmem_addr_o,
    output logic [15:0] ext_dmem_wdata_o,
    output logic        ext_dmem_we_o,
    input  logic [15:0] ext_dmem_rdata_i,

    output logic [7:0]  gpio_o,
    output logic        uart_tx_o,
    output logic        halt_o
);
    localparam logic [15:0] GPIO_ADDR      = 16'hFFF0;
    localparam logic [15:0] TIMER_LO_ADDR  = 16'hFFF1;
    localparam logic [15:0] TIMER_HI_ADDR  = 16'hFFF2;
    localparam logic [15:0] UART_TX_ADDR   = 16'hFFF3;
    localparam logic [15:0] STATUS_ADDR    = 16'hFFF4;

    logic [15:0] core_daddr, core_dwdata, core_drdata;
    logic        core_dwe;
    logic [31:0] timer_q;
    logic [7:0]  gpio_q;
    logic        uart_start;
    logic        uart_busy;
    logic        periph_sel;

    assign periph_sel      = (core_daddr >= GPIO_ADDR);
    assign ext_dmem_addr_o = core_daddr;
    assign ext_dmem_wdata_o= core_dwdata;
    assign ext_dmem_we_o   = core_dwe && !periph_sel;
    assign gpio_o           = gpio_q;

    always_comb begin
        unique case (core_daddr)
            GPIO_ADDR:     core_drdata = {8'h00, gpio_q};
            TIMER_LO_ADDR: core_drdata = timer_q[15:0];
            TIMER_HI_ADDR: core_drdata = timer_q[31:16];
            UART_TX_ADDR:  core_drdata = 16'h0000;
            STATUS_ADDR:   core_drdata = {15'h0000, uart_busy};
            default:       core_drdata = ext_dmem_rdata_i;
        endcase
    end

    assign uart_start = core_dwe && (core_daddr == UART_TX_ADDR) && !uart_busy;

    always_ff @(posedge clk_i or negedge rst_ni) begin
        if (!rst_ni) begin
            timer_q <= 32'h00000000;
            gpio_q  <= 8'h00;
        end else begin
            timer_q <= timer_q + 32'd1;
            if (core_dwe && (core_daddr == GPIO_ADDR))
                gpio_q <= core_dwdata[7:0];
        end
    end

    uart_tx #(.CLKS_PER_BIT(UART_CLKS_PER_BIT)) u_uart_tx (
        .clk_i   (clk_i),
        .rst_ni  (rst_ni),
        .start_i (uart_start),
        .data_i  (core_dwdata[7:0]),
        .tx_o    (uart_tx_o),
        .busy_o  (uart_busy)
    );

    astra_core u_core (
        .clk_i         (clk_i),
        .rst_ni        (rst_ni),
        .imem_addr_o   (imem_addr_o),
        .imem_rdata_i  (imem_rdata_i),
        .dmem_addr_o   (core_daddr),
        .dmem_wdata_o  (core_dwdata),
        .dmem_we_o     (core_dwe),
        .dmem_rdata_i  (core_drdata),
        .halt_o        (halt_o)
    );
endmodule
