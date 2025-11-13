from flows.lint import LintFLow
from flows.synthesys import SynthesysFlow
from flows.prePnR import PrePnRFlow
 
from util import run_flow, listing_flow
from config import CONFIG
from constants import DESIGN_DIR, PDK_ROOT
import argparse

parser = argparse.ArgumentParser(description="Select Flow to run")

fLint = LintFLow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fSynthesys = SynthesysFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)
fPrePnR = PrePnRFlow(config=CONFIG, design_dir=DESIGN_DIR, pdk_root=PDK_ROOT)

list_flow = [fLint, fSynthesys, fPrePnR]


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
	for flf in list_flow:
		f_Name = flf.getFlowAttr()
		if getattr(args, f_Name):
			run_flow(flf, f_Name)
		else: 
			print(f"Non-{f_Name} Mode")
	
	
if __name__ == "__main__":
	main()
