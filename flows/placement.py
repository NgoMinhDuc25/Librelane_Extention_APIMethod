from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker
from .common import Mixin

class PlacementFlow(SequentialFlow, Mixin):

	FlagShort = "-p"
	FlagFull = "--placement"
	Desc = "Run placement flow: Place standard cell in to your design."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)	
		
	Steps = [
	    OpenROAD.GlobalPlacementSkipIO,
		OpenROAD.IOPlacement,
		Odb.CustomIOPlacement,
		Odb.ApplyDEFTemplate,
		OpenROAD.GlobalPlacement,
		Odb.WriteVerilogHeader,
		Checker.PowerGridViolations,
		OpenROAD.STAMidPNR,
		OpenROAD.RepairDesignPostGPL,
		Odb.ManualGlobalPlacement,
		OpenROAD.DetailedPlacement
	]




