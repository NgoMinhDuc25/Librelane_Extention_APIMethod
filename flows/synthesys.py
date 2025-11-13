from librelane.flows import SequentialFlow
from librelane.steps import Yosys, Checker

class SynthesysFlow(SequentialFlow):

	FlagShort = "-s"
	FlagFull = "--synthesis"
	
	Steps= [
		Yosys.JsonHeader,
		Yosys.Synthesis,
		Checker.YosysUnmappedCells,
		Checker.YosysSynthChecks,
		Checker.NetlistAssignStatements
	]
	Desc = "Run synthesis flow: Generating netlist."
	
	def getFlowAttr(self):
		spl = self.FlagFull.split("-")
		return spl[2]
