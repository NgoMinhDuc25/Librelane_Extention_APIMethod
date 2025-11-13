from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker, Magic, KLayout, Misc, Netgen
from .common import Mixin

class SignoffFlow(SequentialFlow, Mixin):

	FlagShort = "-sn"
	FlagFull = "--signoff"
	Desc = "Run signoff flow: signoff."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)

	Steps = [
		OpenROAD.RCX,
		OpenROAD.STAPostPNR,
		OpenROAD.IRDropReport,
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




