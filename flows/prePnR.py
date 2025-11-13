from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD
from .common import Mixin

class PrePnRFlow(SequentialFlow, Mixin):

	FlagShort = "-tp"
	FlagFull = "--prePnR"
	Desc = "Run prePnR flow: The flow includes checking SDC files, macro instances and running pre PnR STA."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)
		
	Steps = [
		OpenROAD.CheckSDCFiles,
		OpenROAD.CheckMacroInstances,
		OpenROAD.STAPrePNR
	]

	

