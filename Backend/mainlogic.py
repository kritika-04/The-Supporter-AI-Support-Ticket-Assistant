import json
import time
from preprocessticket import inspect_ticket
import Moduleclassify
from RAGforsolution import generatesolution , metadatafiltering_embedding , load_data
from Ticketclassify import classify_ticket
# input= {
#       "ticket_id": "T-20001",
#       "created_at": "2026-11-01T10:00:00Z",
#       "client_id": "C-061",
#       "priority": "P3",
#       "module": "finance",
#       "subject": "bank upload again",
#       "description": "FIN-BANK-014 on the bank file. Stops right at the top, no sample with me.",
#       "attachments_text": ""
#     }
input= {
      "ticket_id": "T-20002",
      "created_at": "2026-11-02T10:00:00Z",
      "client_id": "C-062",
      "priority": "P3",
      "module": "inventory",
      "subject": "Part number shortened",
      "description": "Label says 000483 but upload shows 483 and refuses it. INV-SER-014.",
      "attachments_text": ''
    }
response={
    "ticket_id": None,
    "clarity":{
        "is_clear": False,
        "missing_information": [],
        "suggested_rewrite": ""
    },
    "classification": {
        "module":""
    }
}
def AI_support_ticket_solution(input):
    result=inspect_ticket(input)
    if result is None:
        return {"message":"Ticket is None."}
    elif result["status"] == "empty":
        response["ticket_id"]=input["ticket_id"]
        return {"message":"Ticket is empty."}
    elif result["status"] == "incomplete":
        response["ticket_id"]=input["ticket_id"]
        return {"message":"Ticket is incomplete.", "reason": result["reason"]}
    else:
        response["ticket_id"]=input["ticket_id"]
        if(result["status"] == "complete"):
            result = classify_ticket(input["subject"], input["description"], input["attachments_text"])
            # print(result,type(result))
            response["clarity"]["is_clear"]=result["clarity"]["is_clear"]
            response["clarity"]["missing_information"]=result["clarity"]["missing_information"]
            response["clarity"]["suggested_rewrite"]=result["clarity"]["suggested_rewrite"]
            parts = [input.get("description"), input.get("attachments_text")]
            result2=Moduleclassify.classify_ticket(input["subject"], " ".join(p for p in parts if p))
            response["classification"]["module"]=result2["module"]
            if(result["clarity"]["is_clear"]):
                past_tickets=load_data.load_data()
                parts=[input.get("subject"), input.get("description"), input.get("attachments_text")]
                retrieved_sources=metadatafiltering_embedding.retrieve_relevant_context(" ".join(p for p in parts if p), result2["module"], past_tickets, top_k=3)
                solution=generatesolution.generate_solution_prompt(input, retrieved_sources, result2["module"])
                # print(result3)
                # print(solution)
                # if result3:
                #     solution = result3["text"]
                #     latency = result3["latency"]
                #     cost = result3["cost_usd"]
                if not solution:
                     solution = {}
                else:
                    solution = json.loads(solution)
                response["solvable_by_ai"]=solution["solvable_by_ai"]["value"]
                response["requires_technical_team"]=solution["requires_technical_team"]
                response["visibility"]=solution["visibility"]
                response["solution"]=solution["solution"]
                response["technical_solution"]=solution["technical_solution"]
                response["citations"]=solution["citations"]
                response["similar_ticket_ids"]=solution["similar_ticket_ids"]
                response["confidence"]=solution["confidence"]
                # response["cost"]=cost
            return response
# print(AI_support_ticket_solution(input))


