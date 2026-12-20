import json


# def calculate_evaluation_metrics(predictions, ground_truth_list):
#     total_tickets = len(ground_truth_list)

#     correct_solvability = 0
#     clarity_tp, clarity_fp, clarity_fn = 0, 0, 0
#     tech_tp, tech_fp, tech_fn = 0, 0, 0
#     citation_hits = 0
#     total_cost = 0.0

#     # Map ground truth by ticket_id for fast lookup
#     gt_map = {gt["ticket_id"]: gt for gt in ground_truth_list}

#     for pred in predictions:
#         tid = pred["ticket_id"]
#         gt = gt_map.get(tid)
#         if not gt:
#             continue

#         # 1. Solvability Accuracy (R1)
#         if pred["is_support_request"] == gt["is_support_request"]:
#             correct_solvability += 1

#         # 2. Clarity F1 (R2 - Target: is_incomplete == True)
#         pred_inc = pred["is_incomplete"]
#         gt_inc = gt["is_incomplete"]
#         if pred_inc and gt_inc:
#             clarity_tp += 1
#         elif pred_inc and not gt_inc:
#             clarity_fp += 1
#         elif not pred_inc and gt_inc:
#             clarity_fn += 1

#         # 3. Technical Routing F1 (R4 - Target: requires_developer == True)
#         pred_dev = pred["requires_developer"]
#         gt_dev = gt["requires_developer"]
#         if pred_dev and gt_dev:
#             tech_tp += 1
#         elif pred_dev and not gt_dev:
#             tech_fp += 1
#         elif not pred_dev and gt_dev:
#             tech_fn += 1

#         # 4. Citation Hit Rate (R3)
#         gt_source = gt.get("expected_source_id")
#         if gt_source and gt_source in pred.get("sources_used", []):
#             citation_hits += 1

#         # 5. Cost Tracking (R8)
#         total_cost += pred.get("cost_usd", 0.0)

#     # Helper function for F1 Score
#     def compute_f1(tp, fp, fn):
#         precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
#         recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
#         return (
#             (2 * precision * recall) / (precision + recall)
#             if (precision + recall) > 0
#             else 0.0
#         )

#     # Construct final metrics dictionary
#     metrics = {
#         "solvability_accuracy": round(
#             correct_solvability / total_tickets, 4
#         ),
#         "clarity_f1": round(compute_f1(clarity_tp, clarity_fp, clarity_fn), 4),
#         "technical_routing_f1": round(
#             compute_f1(tech_tp, tech_fp, tech_fn), 4
#         ),
#         "citation_hit_rate": round(citation_hits / total_tickets, 4),
#         "avg_cost_usd_per_ticket": round(total_cost / total_tickets, 6),
#     }

#     return metrics
# evaluation_metrics={
#     "solvability_accuracy":0.0,
#     "clarity_f1":0.0,
#     "technical_routing_f1":0.0,
#     "citation_hit_rate":0.0,
#     "avg_cost_usd_per_ticket":0.0
# }
def solvability_accuracy(all_list):
    total_tickets=len(all_list)
    accuracy=0;
    for i in all_list:
        if i["gold"]["solvable_by_ai"] == i["predicted_output"]["solvable_by_ai"]:
            accuracy=accuracy+1
    # evaluation_metrics["solvability_accuracy"] = round(accuracy / total_tickets, 4) if total_tickets > 0 else 0.0
    return round(accuracy / total_tickets, 4) if total_tickets > 0 else 0.0

def clarity_f1(all_list):
    clarity_tp, clarity_fp, clarity_fn = 0, 0, 0
    for i in all_list:
        pred_ic = i["predicted_output"]["is_clear"]
        gt_ic = i["gold"]["is_clear"]
        if pred_ic and gt_ic:
            clarity_tp += 1
        elif pred_ic and not gt_ic:
            clarity_fp += 1
        elif not pred_ic and gt_ic:
            clarity_fn += 1

    precision = clarity_tp / (clarity_tp + clarity_fp) if (clarity_tp + clarity_fp) > 0 else 0.0
    recall = clarity_tp / (clarity_tp + clarity_fn) if (clarity_tp + clarity_fn) > 0 else 0.0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    # evaluation_metrics["clarity_f1"] = round(f1_score, 4)

    return round(f1_score, 4)
def technical_routing_f1(all_list):
    tech_tp, tech_fp, tech_fn = 0, 0, 0
    for i in all_list:
        pred_dev = i["predicted_output"]["requires_technical_team"]
        gt_dev = i["gold"]["requires_technical_team"]
        if pred_dev and gt_dev:
            tech_tp += 1
        elif pred_dev and not gt_dev:
            tech_fp += 1
        elif not pred_dev and gt_dev:
            tech_fn += 1

    precision = tech_tp / (tech_tp + tech_fp) if (tech_tp + tech_fp) > 0 else 0.0
    recall = tech_tp / (tech_tp + tech_fn) if (tech_tp + tech_fn) > 0 else 0.0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    # evaluation_metrics["technical_routing_f1"] = round(f1_score, 4)
    return round(f1_score, 4)

def citation_hit(all_list):
    for i in all_list:
        gt_source = i["gold"].get("relevant_source_id")
        if gt_source and gt_source in i["predicted_output"].get("relevant_source_ids", []):
            citation_hits += 1
    # evaluation_metrics["citation_hit_rate"]=round(citation_hits/len(all_list) , 4)
    return round(citation_hits/len(all_list) , 4)

# def avg_cost_usd_per_ticket(all_list):
#     total=len(all_list)
#     sumc=0.0
#     for i in all_list:
#         sumc=sumc+i["predicted_output"]["cost_used"]
#     return round(sumc/total , 4)
# Final Output: [
    # {'input': {'ticket_id': 'T-20006', 'created_at': '2026-11-06T10:00:00Z', 'client_id': 'C-066', 'priority': 'P3', 'module': 'finance', 'subject': 'Need to see voided payments', 'description': 'Cash book shows paid items but we also need the ones we cancelled. How do we include those for review?', 'attachments_text': None}, 
    #  'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'Turn on Show cancelled in the cash book for this review. Cancelled payments must not count as paid money.', 'relevant_source_ids': ['MOD-FINANCE']}, 'predicted_output': {'error': "'requires_technical_team'"}}, {'input': {'ticket_id': 'T-20007', 'created_at': '2026-11-07T10:00:00Z', 'client_id': 'C-067', 'priority': 'P3', 'module': 'finance', 'subject': 'Old dated batch', 'description': 'These goods are beyond their use-by day. Can support move that day forward so we can send them?', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'Do not edit the date to make expired goods usable. Stores follows the disposal or return process.', 'relevant_source_ids': ['MOD-INVENTORY']}, 'predicted_output': {'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20008', 'created_at': '2026-11-08T10:00:00Z', 'client_id': 'C-068', 'priority': 'P3', 'module': None, 'subject': 'Rate still old', 'description': "Agreed amount isn't coming on the order. Maybe dates? I don't know which customer list is in use.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'Ask for the customer, item, order date, price list and expected rate. Sales admin checks its start and end dates and corrects only a confirmed date mistake.', 'relevant_source_ids': ['MOD-SALES']}, 'predicted_output': {'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}]