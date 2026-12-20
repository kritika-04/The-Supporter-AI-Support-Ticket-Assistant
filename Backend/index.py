import time
import json
import mainlogic
from pathlib import Path
from evaluation_metrics import solvability_accuracy , citation_hit_ratefunc , clarity_f1 , technical_routing_f1
from security import print_output 
# avg_cost_usd_per_ticket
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
    
    return result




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



# input={
#       "ticket_id": "T-20008",
#       "created_at": "2026-11-08T10:00:00Z",
#       "client_id": "C-068",
#       "priority": "P3",
#       "subject": "Rate still old",
#       "description": "Agreed amount isn't coming on the order. Maybe dates? I don't know which customer list is in use.",
#       "attachments_text": ''
#     }
input= {'ticket_id': 'T-20003', 'created_at': '2026-11-03T10:00:00Z', 'client_id': 'C-063', 'priority': 'P2', 'subject': 'Two numbers for one click', 'description': 'One click gives two order numbers after a slow save on 9.2.6. Browser sent it once.', 'attachments_text': None},
#  
loaded_inputs=load_input_data(file_path_input)
final_output=batch_processing(loaded_inputs)
# ans=generate_output_practiceset(input)
for i in final_output:
    # print(print_output(json.loads(i)))
    # print(type(i))
    print(print_output(i))
# print(type(final_output))






