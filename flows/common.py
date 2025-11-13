

class Mixin():

	def __init__(self, FlagFull):
		self.FlagFull = FlagFull
		
	def getFlowAttr(self):
		spl = self.FlagFull.split("-")
		return spl[2]
