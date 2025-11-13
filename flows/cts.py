from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD
from .common import Mixin

class CTSFlow(SequentialFlow, Mixin):

	FlagShort = "-c"
	FlagFull = "--cts"
	Desc = "Run clock tree synthesis flow: Create clock tree."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)	
	
	Steps = [
	    OpenROAD.CTS,
		OpenROAD.ResizerTimingPostCTS
	]




