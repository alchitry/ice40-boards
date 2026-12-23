# Open-source iCE40 build flow (Yosys + nextpnr-ice40 + Project IceStorm)
# Target: Alchitry Cu V2 (iCE40HX8K-CB132)

TOP      ?= top
SOURCES  ?= top.v
PCF      ?= alchitry.pcf
BUILD    ?= build

YOSYS    ?= yosys
NEXTPNR  ?= nextpnr-ice40
ICEPACK  ?= icepack
ICETIME  ?= icetime
ICEPROG  ?= iceprog

.PHONY: all timing prog clean

all: $(BUILD)/$(TOP).bin

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/$(TOP).json: $(SOURCES) | $(BUILD)
	$(YOSYS) -p "read_verilog $(SOURCES); synth_ice40 -top $(TOP) -json $@"

$(BUILD)/$(TOP).asc: $(BUILD)/$(TOP).json $(PCF)
	$(NEXTPNR) --hx8k --package cb132 --freq 100 --json $(BUILD)/$(TOP).json --pcf $(PCF) --asc $@

$(BUILD)/$(TOP).bin: $(BUILD)/$(TOP).asc
	$(ICEPACK) $< $@

timing: $(BUILD)/$(TOP).asc
	$(ICETIME) -d hx8k -P cb132 -mtr $(BUILD)/$(TOP).rpt $<

prog: $(BUILD)/$(TOP).bin
	$(ICEPROG) $<

clean:
	rm -rf $(BUILD)
