CONFIG = {
"PDK": "sky130A",
"DESIGN_NAME": "adder16",
"VERILOG_FILES": ["./src/adder16/adder16.v"],
"CLOCK_PERIOD": 4.8,
"CLOCK_PORT": "clk",
"MAX_FANOUT_CONSTRAINT": 8,
"FP_CORE_UTIL": 40,
"PL_TARGET_DENSITY_PCT": "expr::($FP_CORE_UTIL + 10.0)",
"GPL_CELL_PADDING": 0,
        
"PNR_SDC_FILE": "./src/adder16/adder16.sdc",
"SIGNOFF_SDC_FILE": "./src/adder16/adder16.sdc",
        
"SYNTH_STRATEGY": "DELAY 3"
}


