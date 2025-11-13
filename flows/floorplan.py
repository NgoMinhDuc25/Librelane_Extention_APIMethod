from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb

class FloorplanFlow(SequentialFlow):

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




