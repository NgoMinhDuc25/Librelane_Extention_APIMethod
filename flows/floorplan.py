from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb
from .common import Mixin

class FloorplanFlow(SequentialFlow, Mixin):

	FlagShort = "-f"
	FlagFull = "--floorplan"
	Desc = "Run floorplan flow: The flow includes floorplan and PDN."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)
	
	Steps = [
		OpenROAD.Floorplan,
		Odb.CheckMacroAntennaProperties,
		Odb.SetPowerConnections,
		Odb.ManualMacroPlacement,
		OpenROAD.CutRows,
		OpenROAD.TapEndcapInsertion,
		Odb.AddPDNObstructions,
		OpenROAD.GeneratePDN,
		Odb.RemovePDNObstructions,
		Odb.AddRoutingObstructions
	]
		
    
   



