from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb
from .common import Mixin

class RoutingFlow(SequentialFlow, Mixin):

	FlagShort = "-r"
	FlagFull = "--routing"
	Desc = "Run routing flow: routing signal."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)	

	Steps = [
		OpenROAD.GlobalRouting,
		OpenROAD.CheckAntennas,
		Odb.DiodesOnPorts,
		OpenROAD.RepairAntennas,
		OpenROAD.ResizerTimingPostGRT,
		OpenROAD.DetailedRouting,
		Odb.RemoveRoutingObstructions
	]




