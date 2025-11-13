from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb

class RoutingFlow(SequentialFlow):

    Steps = [
	OpenROAD.GlobalRouting,
	OpenROAD.CheckAntennas,
	Odb.DiodesOnPorts,
	OpenROAD.RepairAntennas,
	OpenROAD.ResizerTimingPostGRT,
	OpenROAD.DetailedRouting,
	Odb.RemoveRoutingObstructions
    ]




