import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--role", default="client")
parser.add_argument("--user", default="user_anon")
parser.add_argument("--assigned-to", default="none")
args = parser.parse_args()

def print_output(result):
    if (args.role == "developer") and (args.user == args.assigned_to):
        return {
                    "solvable_by_ai":result.get("solvable_by_ai", False),"requires_technical_team":result.get("requires_technical_team", False),
                   "solution":result.get("solution", None),"technical_solution":result.get("technical_solution", None)   
                }
    else:
        return {
            "solvable_by_ai":result.get("solvable_by_ai", False),"requires_technical_team":result.get("requires_technical_team", False),
           "solution":result.get("solution", None),"technical_solution":None       
        }
        
