# Solution: {
# "requires_technical_team": false,
# "visibility": "client_visible",
# "solution": {
# "summary": "The import spreadsheet is treating the serial numbers as numbers, which drops their starting zeroes. You need to use the original list and format the Serial column as Text before importing again.",
# "steps": [
# "Use the original list of serial numbers.",
# "Format the Serial column in your spreadsheet as Text so starting zeroes are not dropped.",
# "Preview the full numbers before replacing the failed draft and importing once."
# ],
# "audience": "client"
# },
# "technical_solution": null,
# "citations": [
# {
# "source_type": "ticket",
# "id": "past_tickets.json:T-10038",
# "relevance": 1.0,
# "quote": "The spreadsheet treated serial numbers as numbers and dropped their starting zeroes. Stores uses the original list and makes the Serial column Text. Preview the full numbers before replacing the failed draft and importing once."
# }
# ],
# "similar_ticket_ids": [
# "T-10038"
# ],
# "confidence": 1.0
# }
# {'ticket_id': 'T-20002', 'clarity': {'is_clear': True, 'missing_information': [], 'suggested_rewrite': None}, 'classification': {'module': 'inventory'}}
import time
import json
import mainlogic
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path_input = BASE_DIR / "data" / "p1.json"

final_list=[]

def load_input_data(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
        final_list=[i for i in data ]
    return final_list


def generate_output_practiceset(input):
    result=mainlogic.AI_support_ticket_solution(input)
    predicted_output={
        "is_clear": result["clarity"]["is_clear"],
        "module": result["classification"]["module"],
        "requires_technical_team": result["requires_technical_team"],
        "reference_solution": result["solution"]["summary"] if result["solution"] else None,
        "relevant_source_ids": [citation["id"] for citation in result["citations"]] if result["citations"] else [],
    }
    return predicted_output

def batch_processing(final_list):
    # output_list=[]
    for input in final_list:
        output=generate_output_practiceset(input["input"])
        # print("output generated for ticket_id:", input["ticket_id"])
        time.sleep(1)  # Add a delay of 1 second between each API call
        final_list.append(output)
    return final_list



loaded_inputs=load_input_data(file_path_input)
final_output=batch_processing(loaded_inputs)
print("Final Output:", final_output)
with open(BASE_DIR / "submission" / "practice_output.json", 'w') as f:
    json.dump(final_output, f, indent=4)
# print("Loaded Inputs:", loaded_inputs)


# {'ticket_id': 'T-20002', 
#  'clarity': {'is_clear': True, 'missing_information': [], 'suggested_rewrite': None}, 
#  'classification': {'module': 'inventory'}, 
#  'requires_technical_team': False, 
#  'visibility': 'client_visible', 
#  'solution': {'summary': 'The spreadsheet treated the serial numbers as numbers and dropped their starting zeroes, causing the upload to be refused.', 
# 'steps': ['Use the original list of serial numbers.', 'Format the Serial column as Text so that leading zeroes are preserved.', 'Preview the full numbers before replacing the failed draft and importing once.'], 
# 'audience': 'client'}, 
# 'technical_solution': None, 
# 'citations': [
#     {'source_type': 'ticket', 'id': 'past_tickets.json:T-10038', 'relevance': 0.95, 'quote': 'The spreadsheet treated serial numbers as numbers and dropped their starting zeroes. Stores uses the original list and makes the Serial column Text. Preview the full numbers before replacing the failed draft and importing once.'}]
#     , 'similar_ticket_ids': ['past_tickets.json:T-10038'], 'confidence': 0.95}
# {'is_support_request': None, 'is_incomplete': True, 'missing_details_reason': 'The ticket is missing crucial troubleshooting information, such as the specific error message text, steps to reproduce, the bank file format being used, and a sample file or error log.', 'non_support_reason': None, 'clarity': {'is_clear': False, 'missing_information': ['Error message or log details', 'Steps to reproduce', 'Bank file format', 'Sample file or logs'], 'suggested_rewrite': 'Error FIN-BANK-014 occurs when uploading the bank statement file in the Banking module. The upload process stops immediately at the beginning. Steps to reproduce: 1. Go to Banking > Import. 2. Select file format X. 3. Upload file Y. Result: Error FIN-BANK-014.'}