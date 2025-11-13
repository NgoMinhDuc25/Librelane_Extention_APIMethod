from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD

class PrePnRFlow(SequentialFlow):

	FlagShort = "-tp"
	FlagFull = "--prePnR"

	Steps = [
		OpenROAD.CheckSDCFiles,
		OpenROAD.CheckMacroInstances,
		OpenROAD.STAPrePNR
	]

	Desc = "Run prePnR flow: The flow includes checking SDC files, macro instances and running pre PnR STA."

	def getFlowAttr(self):
		spl = self.FlagFull.split("-")
		return spl[2]

