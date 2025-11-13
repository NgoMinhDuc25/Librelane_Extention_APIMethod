from librelane.flows import SequentialFlow
from librelane.steps import Verilator, Checker
from .common import Mixin

class LintFLow(SequentialFlow, Mixin):

	FlagShort = "-l"
	FlagFull = "--lint"
	Desc = "Run lint flow: Check syntax of VHDL/ Verilog code, preventing from using some 'unexpected' syntax."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)

	Steps = [
		Verilator.Lint,
		Checker.LintTimingConstructs,
		Checker.LintErrors,
		Checker.LintWarnings
	]
	




