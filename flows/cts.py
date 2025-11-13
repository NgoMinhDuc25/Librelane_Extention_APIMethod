from librelane.flows import SequentialFlow
from librelane.steps import OpenROAD

class CTSFlow(SequentialFlow):

    Steps = [
	OpenROAD.CTS,
	OpenROAD.ResizerTimingPostCTS
    ]




