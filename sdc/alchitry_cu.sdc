# Lattice iCEcube2 SDC timing constraints for Alchitry Cu / Cu V2
# 100 MHz onboard oscillator (10.000 ns period) on pin P7
create_clock -name {clk} -period 10.000 [get_ports {clk}]
