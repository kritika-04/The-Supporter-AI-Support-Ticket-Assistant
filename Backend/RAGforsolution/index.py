import generatesolution
import json
# import ask_gemini
import time
import os
import load_data
import metadatafiltering_embedding


def solution(ticket_subject, ticket_description, ticket_attachments,predicted_module):
    start_time = time.perf_counter()

    # Load past tickets data
    past_tickets = load_data.load_data()

    # Filter past tickets based on module and similarity
    ticket_text = f"{ticket_subject} {ticket_description} {' '.join(ticket_attachments)}"
    filtered_tickets = metadatafiltering_embedding.retrieve_relevant_context(
        ticket_text, predicted_module, past_tickets,3
    )

    # Generate solution using Gemini API
    solution_response = generatesolution.generate_solution_prompt(
        ticket_text, filtered_tickets, predicted_module
    )

    latency = time.perf_counter() - start_time
    return solution_response, latency

answer, processing_time = solution("Tax calculation failing on posting invoice", "When posting invoice #9021 in Finance, tax computes 5% instead of 18%", [],"finance")
print("Answer:", json.dumps(answer, indent=2))