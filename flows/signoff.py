from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker, Magic, KLayout, Misc

class SignoffFlow(SequentialFlow):

    Steps = [
	OpenROAD.RCX,
	OpenROAD.STAPostPNR,
	OpenROAD.IRDropRepor,
	Magic.StreamOut,
	KLayout.StreamOut,
	Magic.WriteLEF,
	Odb.CheckDesignAntennaProperties,
	KLayout.XOR,
	Checker.XOR,
	Magic.DRC,
	KLayout.DRC,
	Checker.MagicDRC,
	Checker.KLayoutDRC,
	Magic.SpiceExtraction,
	Checker.IllegalOverlap,
	Netgen.LVS,
	Checker.LVS,
	Checker.SetupViolations,
	Checker.HoldViolations,
	Checker.MaxSlewViolations,
	Checker.MaxCapViolations,
	Misc.ReportManufacturability
    ]




