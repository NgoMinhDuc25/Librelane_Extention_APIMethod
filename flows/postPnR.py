from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker
from .common import Mixin

class PostPnRFlow(SequentialFlow, Mixin):

	FlagShort = "-sp"
	FlagFull = "--postPnR"
	Desc = "Run postPnR flow: complete some steps."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)

	Steps = [
		Checker.TrDRC,
		Odb.ReportDisconnectedPins,
		Checker.DisconnectedPins,
		Odb.ReportWireLength,
		Checker.WireLength,
		OpenROAD.FillInsertion,
		Odb.CellFrequencyTables
	]




