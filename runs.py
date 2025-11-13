from flows.lint import LintFLow
from flows.synthesys import SynthesysFlow
from flows.prePnR import PrePnRFlow
from flows.floorplan import FloorplanFlow
from flows.placement import PlacementFlow
from flows.cts import CTSFlow
from flows.routing import RoutingFlow
from flows.postPnR import PostPnRFlow
from flows.signoff import SignoffFlow
from flows.base import BaseFlow
from util import run_flow, listing_flow
from config import CONFIG
from constants import DESIGN_DIR, PDK_ROOT
import argparse

parser = argparse.ArgumentParser(description="Select Flow to run")

fLint = LintFLow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fSynthesys = SynthesysFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fPrePnR = PrePnRFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fFloorplan = FloorplanFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fPlacement = PlacementFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fCTS = CTSFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fRouting = RoutingFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fPostPnR = PostPnRFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fSignoff = SignoffFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
baseFlow = BaseFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
#Base flow: Lint -> Synthesis -> PrePnR -> Floorplan -> Placement -> CTS -> Routing -> PostPnR -> Signoff
list_flow = [fLint, fSynthesys, fPrePnR, fFloorplan, fPlacement, fCTS, fRouting, fPostPnR, fSignoff]


parser.add_argument(
	    baseFlow.FlagShort, baseFlow.FlagFull,
	    action='store_true',
	    help = baseFlow.Desc,
	    default=False
	)

for fl in list_flow:
	parser.add_argument(
	    fl.FlagShort, fl.FlagFull,
	    action='store_true',
	    help = fl.Desc,
	    default=False
	)

try:
        args = parser.parse_args()
except Exception as e:
        print(f"Lỗi khi parse: {e}")
        sys.exit(1)

def main():
	print(listing_flow())
	f_Name = ""
	if (getattr(args, baseFlow.getFlowAttr())):
		run_flow(baseFlow, baseFlow.getFlowAttr())
	else:
		for flf in list_flow:
			f_Name = flf.getFlowAttr()
			if getattr(args, f_Name):
				run_flow(flf, f_Name)
			else: 
				print(f"Non-{f_Name} Mode")
	
	
if __name__ == "__main__":
	main()
