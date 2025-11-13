from librelane.flows import SequentialFlow
from librelane.steps import Verilator, Checker

class LintFLow(SequentialFlow):

	FlagShort = "-l"
	FlagFull = "--lint"
	Steps = [
		Verilator.Lint,
		Checker.LintTimingConstructs,
		Checker.LintErrors,
		Checker.LintWarnings
	]
	Desc = "Run lint flow: Check syntax of VHDL/ Verilog code, preventing from using some 'unexpected' syntax."

	def getFlowAttr(self):
		spl = self.FlagFull.split("-")
		return spl[2]


