from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD, Odb, Checker

class PostPnRFlow(SequentialFlow):

    Steps = [
	Checker.TrDRC,
	Odb.ReportDisconnectedPins,
	Checker.DisconnectedPins,
	Odb.ReportWireLength,
	Checker.WireLength,
	OpenROAD.FillInsertion,
	Odb.CellFrequencyTables
    ]




