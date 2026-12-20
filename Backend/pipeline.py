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
from evaluation_metrics import solvability_accuracy , citation_hit_ratefunc , clarity_f1 , technical_routing_f1 
# ,avg_cost_usd_per_ticket
BASE_DIR = Path(__file__).resolve().parent
file_path_input = BASE_DIR / "data" / "practice_tickets.json"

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
        "solvable_by_ai":result["solvable_by_ai"],
        "module": result["classification"]["module"],
        "requires_technical_team": result["requires_technical_team"],
        "reference_solution": result["solution"]["summary"] if result["solution"] else None,
        "relevant_source_ids": [citation["id"] for citation in result["citations"]] if result["citations"] else [],
    }
    return predicted_output


# def batch_processing(final_list):
#     # output_list=[]
#     for input in final_list:
#         # print(input['input'])
#         output=generate_output_practiceset(input.get('input'))
#         # print("output generated for ticket_id:", input["ticket_id"])
#         time.sleep(1)  # Add a delay of 1 second between each API call
#         final_list.append(output)
#     return final_list

def batch_processing(final_list):

    evaluated_list = []

    for index, item in enumerate(final_list, start=1):

        print(f"\nProcessing ticket {index}/{len(final_list)}")

        ticket_input = item.get("input")

        if not isinstance(ticket_input, dict):
            print("Invalid input. Skipping ticket.")
            continue

        try:
            predicted_output = generate_output_practiceset(ticket_input)

        except Exception as e:
            print("Error:", str(e))
            predicted_output = {
                "error": str(e)
            }

        evaluated_list.append({
            "input": item.get("input", {}),
            "gold": item.get("gold", {}),
            "predicted_output": predicted_output
        })

        print("Completed:", ticket_input.get("ticket_id"))

        time.sleep(10)

    return evaluated_list




loaded_inputs=load_input_data(file_path_input)

final_output=batch_processing(loaded_inputs)
print("Final Output:", final_output)

print(f"Eval metrics {solvability_accuracy(final_output)}")
print(f"Eval metrics {clarity_f1(final_output)}")
print(f"Eval metrics {citation_hit_ratefunc(final_output)}")
print(f"Eval metrics {technical_routing_f1(final_output)}")
evaluation_metrics={
    "solvability_accuracy":solvability_accuracy(final_output),
    "clarity_f1":clarity_f1(final_output),
    "technical_routing_f1":technical_routing_f1(final_output),
    "citation_hit_rate":citation_hit_ratefunc(final_output),
    # "avg_cost_usd_per_ticket":avg_cost_usd_per_ticket(final_output)
}
print(evaluation_metrics)
# with open(BASE_DIR / "submission" / "practice_output.json", 'w') as f:
#     json.dump(final_output, f, indent=4)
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



# Final Output: [
#     {'input': 
#      {'ticket_id': 'T-20006', 
#       'created_at': '2026-11-06T10:00:00Z', 
#       'client_id': 'C-066', 
#       'priority': 'P3', 
#       'module': 'finance', 
#       'subject': 'Need to see voided payments', 
#       'description': 'Cash book shows paid items but we also need the ones we cancelled. How do we include those for review?', 
#       'attachments_text': None
#       }, 
#       'gold': 
#       {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'Turn on Show cancelled in the cash book for this review. Cancelled payments must not count as paid money.', 'relevant_source_ids': ['MOD-FINANCE']}, 
#       'predicted_output': {'error': "'requires_technical_team'"}}, 
#       {'input': {'ticket_id': 'T-20007', 'created_at': '2026-11-07T10:00:00Z', 'client_id': 'C-067', 'priority': 'P3', 'module': 'finance', 'subject': 'Old dated batch', 'description': 'These goods are beyond their use-by day. Can support move that day forward so we can send them?', 'attachments_text': None}, 
#        'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'Do not edit the date to make expired goods usable. Stores follows the disposal or return process.', 'relevant_source_ids': ['MOD-INVENTORY']}, 
#        'predicted_output': {'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}, 
#        {'input': {'ticket_id': 'T-20008', 'created_at': '2026-11-08T10:00:00Z', 'client_id': 'C-068', 'priority': 'P3', 'module': None, 'subject': 'Rate still old', 'description': "Agreed amount isn't coming on the order. Maybe dates? I don't know which customer list is in use.", 'attachments_text': None}, 
#         'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'Ask for the customer, item, order date, price list and expected rate. Sales admin checks its start and end dates and corrects only a confirmed date mistake.', 'relevant_source_ids': ['MOD-SALES']}, 
#         'predicted_output': {'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}]