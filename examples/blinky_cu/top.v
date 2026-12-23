// Minimal blinky + USB-UART loopback starter for Alchitry Cu / Cu V2
module top (
    input  wire       clk,    // 100 MHz oscillator
    input  wire       rst_n,  // Active-low reset button
    output wire [7:0] led,    // 8 onboard LEDs
    input  wire       usb_rx, // FTDI -> FPGA
    output wire       usb_tx  // FPGA -> FTDI
);
    // Synchronize active-low reset button
    reg [3:0] rst_sync = 4'hF;
    wire rst = rst_sync[3];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            rst_sync <= 4'hF;
        else
            rst_sync <= {rst_sync[2:0], 1'b0};
    end

    // Free-running counter; upper 8 bits drive the onboard LEDs
    reg [27:0] counter = 28'd0;

    always @(posedge clk) begin
        if (rst)
            counter <= 28'd0;
        else
            counter <= counter + 28'd1;
    end

    assign led    = counter[27:20];
    assign usb_tx = usb_rx; // Echo serial data back to host
endmodule
