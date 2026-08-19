module astra_core (
    input  logic        clk_i,
    input  logic        rst_ni,
    output logic [15:0] imem_addr_o,
    input  logic [15:0] imem_rdata_i,
    output logic [15:0] dmem_addr_o,
    output logic [15:0] dmem_wdata_o,
    output logic        dmem_we_o,
    input  logic [15:0] dmem_rdata_i,
    output logic        halt_o
);
    logic [15:0] regs [0:7];
    logic [15:0] pc_q, pc_d;
    logic        halt_q, halt_d;
    logic        wb_en;
    logic [2:0]  wb_rd;
    logic [15:0] wb_data;

    logic [3:0] opcode;
    logic [2:0] rd, rs1, rs2;
    logic signed [15:0] imm6_s, imm9_s;
    logic [15:0] rs1_val, rs2_val;
    integer i;

    assign opcode     = imem_rdata_i[15:12];
    assign rd         = imem_rdata_i[11:9];
    assign rs1        = imem_rdata_i[8:6];
    assign rs2        = imem_rdata_i[5:3];
    assign imm6_s     = {{10{imem_rdata_i[5]}}, imem_rdata_i[5:0]};
    assign imm9_s     = {{7{imem_rdata_i[8]}}, imem_rdata_i[8:0]};
    assign rs1_val    = (rs1 == 3'd0) ? 16'h0000 : regs[rs1];
    assign rs2_val    = (rs2 == 3'd0) ? 16'h0000 : regs[rs2];
    assign imem_addr_o = pc_q;
    assign halt_o      = halt_q;

    always_comb begin
        pc_d         = pc_q + 16'd1;
        halt_d       = halt_q;
        wb_en        = 1'b0;
        wb_rd        = rd;
        wb_data      = 16'h0000;
        dmem_addr_o  = rs1_val + imm6_s;
        dmem_wdata_o = regs[rd];
        dmem_we_o    = 1'b0;

        unique case (opcode)
            4'h0: begin end // NOP
            4'h1: begin wb_en = 1'b1; wb_data = rs1_val + rs2_val; end // ADD
            4'h2: begin wb_en = 1'b1; wb_data = rs1_val - rs2_val; end // SUB
            4'h3: begin wb_en = 1'b1; wb_data = rs1_val & rs2_val; end // AND
            4'h4: begin wb_en = 1'b1; wb_data = rs1_val | rs2_val; end // OR
            4'h5: begin wb_en = 1'b1; wb_data = rs1_val ^ rs2_val; end // XOR
            4'h6: begin wb_en = 1'b1; wb_data = rs1_val + imm6_s; end // ADDI
            4'h7: begin wb_en = 1'b1; wb_data = dmem_rdata_i; end // LD
            4'h8: begin dmem_we_o = 1'b1; dmem_wdata_o = regs[rd]; end // ST
            4'h9: begin // BEQ: compare fields [11:9] and [8:6]
                if (((rd == 3'd0) ? 16'h0000 : regs[rd]) == rs1_val)
                    pc_d = pc_q + 16'd1 + imm6_s;
            end
            4'hA: begin // JAL
                wb_en   = 1'b1;
                wb_data = pc_q + 16'd1;
                pc_d    = pc_q + 16'd1 + imm9_s;
            end
            4'hB: begin wb_en = 1'b1; wb_data = {imem_rdata_i[8:0], 7'b0}; end // LUI
            4'hC: begin wb_en = 1'b1; wb_data = rs1_val * rs2_val; end // MUL (low 16 bits)
            4'hD: begin wb_en = 1'b1; wb_data = rs1_val << rs2_val[3:0]; end // SHL
            4'hE: begin wb_en = 1'b1; wb_data = rs1_val >> rs2_val[3:0]; end // SHR
            4'hF: begin halt_d = 1'b1; pc_d = pc_q; end // HALT
            default: begin end
        endcase
    end

    always_ff @(posedge clk_i or negedge rst_ni) begin
        if (!rst_ni) begin
            pc_q   <= 16'h0000;
            halt_q <= 1'b0;
            for (i = 0; i < 8; i = i + 1)
                regs[i] <= 16'h0000;
        end else begin
            if (!halt_q) begin
                pc_q   <= pc_d;
                halt_q <= halt_d;
                if (wb_en && (wb_rd != 3'd0))
                    regs[wb_rd] <= wb_data;
            end
            regs[0] <= 16'h0000;
        end
    end

`ifdef FORMAL
    always_ff @(posedge clk_i) begin
        if (rst_ni) begin
            assert(regs[0] == 16'h0000);
            if ($past(halt_q)) assert(halt_q);
            if ($past(rst_ni) && !$past(halt_q) && $past(opcode) == 4'hF)
                assert(halt_q);
        end
    end
`endif
endmodule
