module uart_tx #(
    parameter integer CLKS_PER_BIT = 16
) (
    input  logic       clk_i,
    input  logic       rst_ni,
    input  logic       start_i,
    input  logic [7:0] data_i,
    output logic       tx_o,
    output logic       busy_o
);
    logic [9:0] shreg_q;
    logic [3:0] bit_q;
    logic [$clog2(CLKS_PER_BIT)-1:0] clk_q;
    logic busy_q;

    assign tx_o   = busy_q ? shreg_q[0] : 1'b1;
    assign busy_o = busy_q;

    always_ff @(posedge clk_i or negedge rst_ni) begin
        if (!rst_ni) begin
            shreg_q <= 10'h3FF;
            bit_q   <= 4'd0;
            clk_q   <= '0;
            busy_q  <= 1'b0;
        end else begin
            if (!busy_q) begin
                if (start_i) begin
                    shreg_q <= {1'b1, data_i, 1'b0};
                    bit_q   <= 4'd0;
                    clk_q   <= '0;
                    busy_q  <= 1'b1;
                end
            end else if (clk_q == CLKS_PER_BIT-1) begin
                clk_q   <= '0;
                shreg_q <= {1'b1, shreg_q[9:1]};
                if (bit_q == 4'd9) begin
                    busy_q <= 1'b0;
                    bit_q  <= 4'd0;
                end else begin
                    bit_q <= bit_q + 4'd1;
                end
            end else begin
                clk_q <= clk_q + 1'b1;
            end
        end
    end
endmodule
