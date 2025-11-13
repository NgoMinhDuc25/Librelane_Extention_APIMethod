from librelane.flows import SequentialFlow
from librelane.steps import Yosys, Checker
from .common import Mixin

class SynthesysFlow(SequentialFlow, Mixin):

	FlagShort = "-s"
	FlagFull = "--synthesis"
	Desc = "Run synthesis flow: Generating netlist."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)
			
	Steps= [
		Yosys.JsonHeader,
		Yosys.Synthesis,
		Checker.YosysUnmappedCells,
		Checker.YosysSynthChecks,
		Checker.NetlistAssignStatements
	]
	

