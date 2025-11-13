import datetime
import constants
import json
import os

# "ANSI color codes" 
class Colors:
    HEADER = '\033[95m'  
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    ENDC = '\033[0m'     # RESET 

def header(author="Ngo Minh Duc", creation_date=None):

    if creation_date is None:
        creation_date = datetime.date.today().strftime("%B %d, %Y")
        
    print(f"{Colors.YELLOW}+--------------------------------------------+{Colors.ENDC}")
    print(f"{Colors.YELLOW}| {Colors.BOLD}{Colors.BLUE}Author:	{Colors.UNDERLINE}	{author}{Colors.ENDC}")
    print(f"{Colors.YELLOW}| {Colors.BOLD}{Colors.GREEN}Creation Date:{Colors.ENDC}	{creation_date}")
    print(f"{Colors.YELLOW}+--------------------------------------------+{Colors.ENDC}")

def run_flow(flow, flow_name):
	design_dir = "."
	header()
	flow.start(tag= constants.TAG_NAME)
	current_dir = os.path.dirname(__file__)
	parent_dir = os.path.dirname(current_dir)
	metric_path = os.path.join(parent_dir, f'runs/{constants.TAG_NAME}/final/metrics.json')
	print(f"--- {flow_name} FLow Completed !!! ---")
	print("--- Metrics.json is showed bellow !!! ---")
	try:
		with open(metric_path, 'r') as f:
			data = json.load(f)
			print(json.dumps(data, indent=4))
	except FileNotFoundError:
		print(f"Error: The file '{metric_path}' was not found.")
	
	
def listing_flow():
	rs = []
	current_dir = os.path.dirname(__file__)
	flow_dir = f"{current_dir}/flows"
	files = os.listdir(flow_dir)
	for f in files:
		split_fname = f.split(".")
		if (len(split_fname) == 2):
			rs.append(split_fname[0])
	return rs
		
		
		
		
