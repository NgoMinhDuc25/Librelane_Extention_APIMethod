from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb

class PlacementFlow(SequentialFlow):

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




