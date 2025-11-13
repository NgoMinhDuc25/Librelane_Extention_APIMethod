from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker, Magic, KLayout, Misc, Netgen, Verilator, Yosys
from .common import Mixin

class BaseFlow(SequentialFlow, Mixin):

	FlagShort = "-a"
	FlagFull = "--fullFLow"
	Desc = "Run full flow: Lint -> Synthesis -> PrePnR -> Floorplan -> Placement -> CTS -> Routing -> PostPnR -> Signoff."
	
	def __init__(self, config, design_dir, pdk_root):
		SequentialFlow.__init__(self, config=config, design_dir=design_dir, pdk_root=pdk_root)
		Mixin.__init__(self, FlagFull=self.FlagFull)

	Steps = [
		Verilator.Lint,
		Checker.LintTimingConstructs,
		Checker.LintErrors,
		Checker.LintWarnings,
		Yosys.JsonHeader,
		Yosys.Synthesis,
		Checker.YosysUnmappedCells,
		Checker.YosysSynthChecks,
		Checker.NetlistAssignStatements,
		OpenROAD.CheckSDCFiles,
		OpenROAD.CheckMacroInstances,
		OpenROAD.STAPrePNR,
		OpenROAD.Floorplan,
		Odb.CheckMacroAntennaProperties,
		Odb.SetPowerConnections,
		Odb.ManualMacroPlacement,
		OpenROAD.CutRows,
		OpenROAD.TapEndcapInsertion,
		Odb.AddPDNObstructions,
		OpenROAD.GeneratePDN,
		Odb.RemovePDNObstructions,
		Odb.AddRoutingObstructions,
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
		OpenROAD.DetailedPlacement,
		OpenROAD.CTS,
		OpenROAD.ResizerTimingPostCTS,
		OpenROAD.GlobalRouting,
		OpenROAD.CheckAntennas,
		Odb.DiodesOnPorts,
		OpenROAD.RepairAntennas,
		OpenROAD.ResizerTimingPostGRT,
		OpenROAD.DetailedRouting,
		Odb.RemoveRoutingObstructions,
		Checker.TrDRC,
		Odb.ReportDisconnectedPins,
		Checker.DisconnectedPins,
		Odb.ReportWireLength,
		Checker.WireLength,
		OpenROAD.FillInsertion,
		Odb.CellFrequencyTables,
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




