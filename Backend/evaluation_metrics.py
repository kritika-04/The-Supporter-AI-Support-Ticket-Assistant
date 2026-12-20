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
        predicted = i.get("predicted_output", {})
        if "error" in predicted:
            continue
        if i["gold"]["solvable_by_ai"] == i["predicted_output"]["solvable_by_ai"]:
            accuracy=accuracy+1
    # evaluation_metrics["solvability_accuracy"] = round(accuracy / total_tickets, 4) if total_tickets > 0 else 0.0
    return round(accuracy / total_tickets, 4) if total_tickets > 0 else 0.0

def clarity_f1(all_list):
    clarity_tp, clarity_fp, clarity_fn = 0, 0, 0
    for i in all_list:
        predicted = i.get("predicted_output", {})
        if "error" in predicted:
            continue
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
        predicted = i.get("predicted_output", {})
        if "error" in predicted:
            continue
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
    return round(f1_score)

def citation_hit_ratefunc(all_list):
    citation_hits=0.0
    for i in all_list:
        predicted = i.get("predicted_output", {})
        if "error" in predicted:
            continue
        gt_source = i["gold"].get("relevant_source_id")
        if gt_source and gt_source in i["predicted_output"].get("relevant_source_ids", []):
            citation_hits += 1
    # evaluation_metrics["citation_hit_rate"]=round(citation_hits/len(all_list) , 4)
    return round(citation_hits/len(all_list) )


def avg_cost_usd_per_ticket(all_list):
    total=len(all_list)
    sumc=0.0
    for i in all_list:
        predicted = i.get("predicted_output", {})
        if "error" in predicted:
            continue
        sumc=sumc+i["predicted_output"]["cost"]
    return round(sumc/total , 4)
# Final Output: [
    # {'input': {'ticket_id': 'T-20006', 'created_at': '2026-11-06T10:00:00Z', 'client_id': 'C-066', 'priority': 'P3', 'module': 'finance', 'subject': 'Need to see voided payments', 'description': 'Cash book shows paid items but we also need the ones we cancelled. How do we include those for review?', 'attachments_text': None}, 
    #  'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'Turn on Show cancelled in the cash book for this review. Cancelled payments must not count as paid money.', 'relevant_source_ids': ['MOD-FINANCE']}, 'predicted_output': {'error': "'requires_technical_team'"}}, {'input': {'ticket_id': 'T-20007', 'created_at': '2026-11-07T10:00:00Z', 'client_id': 'C-067', 'priority': 'P3', 'module': 'finance', 'subject': 'Old dated batch', 'description': 'These goods are beyond their use-by day. Can support move that day forward so we can send them?', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'Do not edit the date to make expired goods usable. Stores follows the disposal or return process.', 'relevant_source_ids': ['MOD-INVENTORY']}, 'predicted_output': {'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20008', 'created_at': '2026-11-08T10:00:00Z', 'client_id': 'C-068', 'priority': 'P3', 'module': None, 'subject': 'Rate still old', 'description': "Agreed amount isn't coming on the order. Maybe dates? I don't know which customer list is in use.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'Ask for the customer, item, order date, price list and expected rate. Sales admin checks its start and end dates and corrects only a confirmed date mistake.', 'relevant_source_ids': ['MOD-SALES']}, 'predicted_output': {'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'We are unable to fulfill the request to move the expiration date forward for goods that are beyond their use-by day. Further technical investigation or support guidance is needed for handling expired inventory.', 'relevant_source_ids': []}}]


# Final Output: 
# [{'input': {'ticket_id': 'T-20001', 'created_at': '2026-11-01T10:00:00Z', 'client_id': 'C-061', 'priority': 'P3', 'module': 'finance', 'subject': 'bank upload again', 'description': 'FIN-BANK-014 on the bank file. Stops right at the top, no sample with me.', 'attachments_text': None}, 
# 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'Ask for a sample and the saved upload profile; do not assume the cause yet. If its heading is being read as a transaction, copy the profile, start at row 2, preview and check for an earlier load before importing once.', 'relevant_source_ids': ['T-10029']}, 
# 'predicted_output': {'error': "'solvable_by_ai'"}}, 
# 
# 
# {'input': {'ticket_id': 'T-20002', 'created_at': '2026-11-02T10:00:00Z', 'client_id': 'C-062', 'priority': 'P3', 'module': 'inventory', 'subject': 'Part number shortened', 'description': 'Label says 000483 but upload shows 483 and refuses it. INV-SER-014.', 'attachments_text': None}, 
# 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'Use the original serial list and set its Serial column to Text. Check the starting zeroes in preview before replacing the failed draft and importing once.', 'relevant_source_ids': ['T-10038']}, 
# 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'The spreadsheet application treated the serial numbers as numbers and dropped their starting zeroes, causing the upload rejection.', 'relevant_source_ids': ['past_tickets.json:T-10038']}}, 
# {'input': {'ticket_id': 'T-20003', 'created_at': '2026-11-03T10:00:00Z', 'client_id': 'C-063', 'priority': 'P2', 'module': 'finance', 'subject': 'Two numbers for one click', 'description': 'One click gives two order numbers after a slow save on 9.2.6. Browser sent it once.', 'attachments_text': None},
#  'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'sales', 'requires_technical_team': True, 'reference_solution': 'Public: send this to the technical team. Assigned developer only: compare so-save-handler with SO_SAVE_REQUEST, apply HF-9.2.6-044, cancel only a confirmed unposted duplicate and test a delayed save.', 'relevant_source_ids': ['T-10043']}, 
# 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'sales', 'requires_technical_team': True, 'reference_solution': 'This issue involves a slow save resulting in multiple order numbers being generated from a single click. This requires further technical investigation by our support team.', 'relevant_source_ids': []}}, 
# {'input': {'ticket_id': 'T-20004', 'created_at': '2026-11-04T10:00:00Z', 'client_id': 'C-064', 'priority': 'P2', 'module': None, 'subject': 'Days look doubled', 'description': "HR-ATT-206 after trying the upload again. Days look twice as high; I don't have the clock file or pay status.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'hr_payroll', 'requires_technical_team': True, 'reference_solution': 'Ask for the clock records, upload and pay approval status; send to technical for checking. Assigned developer only, if raw records are single and pay is unapproved: stop att-summary-worker, check ATT_IMPORT_CHECKPOINT, apply HF-9.2.6-063 and rebuild only that summary; compare with HR.', 'relevant_source_ids': ['T-10053']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'hr_payroll', 'requires_technical_team': True, 'reference_solution': 'The attendance days appear doubled due to an upload being counted twice following a retry. This issue has been escalated to our technical team to stop the attendance summary worker, check checkpoints, and apply the required hotfix.', 'relevant_source_ids': ['past_tickets.json:T-10053']}}, {'input': {'ticket_id': 'T-20005', 'created_at': '2026-11-05T10:00:00Z', 'client_id': 'C-065', 'priority': 'P3', 'module': 'procurement', 'subject': 'Supplier file refuses parts', 'description': "Their product numbers won't go into our buying upload. Don't have an example or our matching number yet.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'procurement', 'requires_technical_team': False, 'reference_solution': 'Ask for the supplier file, one rejected part, intended item and purchase unit. If the part link is missing, the buyer adds the approved link and unit in Supplier Catalogue > Item Mapping, then previews before importing.', 'relevant_source_ids': ['T-10047']}, 'predicted_output': {'is_clear': False, 'solvable_by_ai': True, 'module': 'procurement', 'requires_technical_team': True, 'reference_solution': 'The attendance days appear doubled due to an upload being counted twice following a retry. This issue has been escalated to our technical team to stop the attendance summary worker, check checkpoints, and apply the required hotfix.', 'relevant_source_ids': ['past_tickets.json:T-10053']}}, {'input': {'ticket_id': 'T-20006', 'created_at': '2026-11-06T10:00:00Z', 'client_id': 'C-066', 'priority': 'P3', 'module': 'finance', 'subject': 'Need to see voided payments', 'description': 'Cash book shows paid items but we also need the ones we cancelled. How do we include those for review?', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'Turn on Show cancelled in the cash book for this review. Cancelled payments must not count as paid money.', 'relevant_source_ids': ['MOD-FINANCE']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'The available knowledge base does not contain instructions on how to include cancelled or voided payments in the cash book view. This issue requires further technical investigation or support assistance.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20007', 'created_at': '2026-11-07T10:00:00Z', 'client_id': 'C-067', 'priority': 'P3', 'module': 'finance', 'subject': 'Old dated batch', 'description': 'These goods are beyond their use-by day. Can support move that day forward so we can send them?', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'Do not edit the date to make expired goods usable. Stores follows the disposal or return process.', 'relevant_source_ids': ['MOD-INVENTORY']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'We are unable to process requests to modify use-by dates for expired goods using documented support procedures. This issue requires further technical investigation.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20008', 'created_at': '2026-11-08T10:00:00Z', 'client_id': 'C-068', 'priority': 'P3', 'module': None, 'subject': 'Rate still old', 'description': "Agreed amount isn't coming on the order. Maybe dates? I don't know which customer list is in use.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'Ask for the customer, item, order date, price list and expected rate. Sales admin checks its start and end dates and corrects only a confirmed date mistake.', 'relevant_source_ids': ['MOD-SALES']}, 'predicted_output': {'is_clear': False, 'solvable_by_ai': False, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'We are unable to process requests to modify use-by dates for expired goods using documented support procedures. This issue requires further technical investigation.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20009', 'created_at': '2026-11-09T10:00:00Z', 'client_id': 'C-069', 'priority': 'P3', 'module': 'procurement', 'subject': 'Do not accept the surplus', 'description': 'PRC-GR-055 for 46 received against 40 ordered. Buyer wants six sent away, no change to the agreed order.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'procurement', 'requires_technical_team': False, 'reference_solution': 'Return the six unwanted units and record only the accepted 40. Keep the order and its allowed extra amount unchanged.', 'relevant_source_ids': ['MOD-PROCUREMENT']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'procurement', 'requires_technical_team': False, 'reference_solution': 'You received more items than ordered (error PRC-GR-055), and the buyer wants the surplus of six items returned rather than amending the order quantity.', 'relevant_source_ids': ['past_tickets.json:T-10009']}}, {'input': {'ticket_id': 'T-20010', 'created_at': '2026-11-10T10:00:00Z', 'client_id': 'C-070', 'priority': 'P3', 'module': 'hr_payroll', 'subject': 'Older slip not listed', 'description': "Last December's slip was published, but the employee page is searching this year. How to find it?", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'hr_payroll', 'requires_technical_team': False, 'reference_solution': 'Choose the correct year on the employee page and search again for the published payslip.', 'relevant_source_ids': ['MOD-HR_PAYROLL']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'hr_payroll', 'requires_technical_team': False, 'reference_solution': 'The employee is unable to view or locate the older payslip because of access or menu visibility settings.', 'relevant_source_ids': ['past_tickets.json:T-10010']}}, {'input': {'ticket_id': 'T-20011', 'created_at': '2026-11-11T10:00:00Z', 'client_id': 'C-071', 'priority': 'P2', 'module': 'sales', 'subject': 'Download and review', 'description': 'FIN-PRINT-620 since the update: screen rows are there, PDF empty. We also need voided payments visible in the cash book.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': True, 'reference_solution': 'Public: send the PDF fault to technical and turn on Show cancelled for the cash book review; cancelled payments are not paid money. Assigned developer only: restore approved fonts, rebuild report-font-cache, restart cashbook-renderer and compare a small PDF with the screen.', 'relevant_source_ids': ['T-10032', 'MOD-FINANCE']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'The reported issue regarding error code FIN-PRINT-620 and voided payments in the cash book requires further technical investigation as there is no matching knowledge base source available.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20012', 'created_at': '2026-11-12T10:00:00Z', 'client_id': 'C-072', 'priority': 'P3', 'module': None, 'subject': 'Count list and box sizes', 'description': 'Count screen is blank until we choose the store and day. Then upload preview counts each box as one piece, though item box sizes are already saved.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 
# 'requires_technical_team': False, 'reference_solution': "Select the count's store and date and refresh before starting another count. Map the sheet's Count unit column, preview the existing carton conversion and get the stores supervisor to check the quantity before loading.", 'relevant_source_ids': ['T-10035', 'MOD-INVENTORY']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'The retrieved knowledge base does not contain a documented solution for count list upload preview issues involving box sizes. Further technical investigation is required.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20013', 'created_at': '2026-11-13T10:00:00Z', 'client_id': 'C-073', 'priority': 'P3', 'module': 'sales', 'subject': 'Customer print choices', 'description': "One client's bill is in the wrong language and hides the discount. Amounts are right; we want both print choices corrected.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': "Sales admin sets the customer's agreed Document language and turns on Show discount in that customer's print choices. Preview and reprint a sample without cancelling the bill.", 'relevant_source_ids': ['T-10042', 'MOD-SALES']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': "One customer's bill is printing headings in another language because the customer's print language overrides the user's screen language. The sales admin needs to correct the Document language on that customer's record and reprint a sample without cancelling the bill.", 'relevant_source_ids': ['past_tickets.json:T-10042']}}, {'input': {'ticket_id': 'T-20014', 'created_at': '2026-11-14T10:00:00Z', 'client_id': 'C-074', 'priority': 'P2', 'module': 'procurement', 'subject': 'Order PDF and recipient', 'description': 'PRC-PDF-116 after the update; later lines are missing. Order emails also reach the supplier employee who left; buyer has the new email.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'procurement', 'requires_technical_team': True, 'reference_solution': "Public: send the missing-page fault to technical; update Order email with the buyer's confirmed address and resend once. Assigned developer only: apply HF-9.2.6-052 to po-pdf-renderer, clear affected PO_PDF_CACHE entries and compare all printed lines and totals.", 'relevant_source_ids': ['T-10049', 'MOD-PROCUREMENT']}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': True, 'module': 'procurement', 'requires_technical_team': True, 'reference_solution': 'The order PDF is missing later lines after the recent system update (Error PRC-PDF-116). This requires technical intervention to apply the required fix to the PDF renderer.', 'relevant_source_ids': ['past_tickets.json:T-10049']}}, {'input': {'ticket_id': 'T-20015', 'created_at': '2026-11-15T10:00:00Z', 'client_id': 'C-075', 'priority': 'P3', 'module': 'finance', 'subject': 'Leave and bank day', 'description': "Time sheet still says absent after leave was approved. Bank preview has no day for payment either. Don't have the run statuses here.", 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': False, 'module': 'hr_payroll', 'requires_technical_team': False, 'reference_solution': 'Ask for employee, month and approval status of attendance and pay. Refresh approved leave only on an unapproved attendance draft and review with HR; for an approved pay run with a missing payment day, payroll admin enters Pay date and checks a fresh bank preview.', 'relevant_source_ids': ['T-10050', 'MOD-HR_PAYROLL']}, 'predicted_output': {'is_clear': False, 'solvable_by_ai': True, 'module': 'hr_payroll', 'requires_technical_team': True, 'reference_solution': 'The order PDF is missing later lines after the recent system update (Error PRC-PDF-116). This requires technical intervention to apply the required fix to the PDF renderer.', 'relevant_source_ids': ['past_tickets.json:T-10049']}}, {'input': {'ticket_id': 'T-20016', 'created_at': '2026-11-16T10:00:00Z', 'client_id': 'C-076', 'priority': 'P3', 'module': None, 'subject': 'Workshop needed', 'description': 'We want a workshop quote for staff, still deciding the topic and number of people. Can someone give a price?', 'attachments_text': None}, 'gold': {'solvable_by_ai': False, 'is_clear': False, 'module': 'other', 'requires_technical_team': False, 'reference_solution': 'Ask for the topic and attendees and route the training quotation for manual handling. The knowledge base provides no course specification or price.', 'relevant_source_ids': []}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'others', 'requires_technical_team': False, 'reference_solution': 'The request concerns pricing and arranging a workshop or training session, which requires account management assistance.', 'relevant_source_ids': ['past_tickets.json:T-10025', 'past_tickets.json:T-10028']}}, {'input': {'ticket_id': 'T-20017', 'created_at': '2026-11-17T10:00:00Z', 'client_id': 'C-077', 'priority': 'P3', 'module': 'sales', 'subject': 'Add birthday offers', 'description': 'Build a new birthday coupon feature for our customers. We have never had coupons here.', 'attachments_text': None}, 'gold': {'solvable_by_ai': False, 'is_clear': True, 'module': 'sales', 'requires_technical_team': False, 'reference_solution': 'Handle this new feature request manually and obtain its requirements. There is no documented implementation to propose.', 'relevant_source_ids': []}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'others', 'requires_technical_team': False, 'reference_solution': 'This request is for a new feature (birthday coupon feature) which falls outside the scope of standard support. New feature requests require a project or development request rather than a support ticket.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20018', 'created_at': '2026-11-18T10:00:00Z', 'client_id': 'C-078', 'priority': 'P3', 'module': 'finance', 'subject': 'Statement leaves out a bill', 'description': 'FIN-STMT-733: customer statement misses one posted bill. Same customer and period, not a draft; all statuses selected.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'finance', 'requires_technical_team': False, 'reference_solution': 'No documented answer explains this missing posted bill. Collect the bill reference, statement filters and dated evidence for functional investigation; do not invent a report setting or post another bill.', 'relevant_source_ids': []}, 'predicted_output': {'error': "'solvable_by_ai'"}}, {'input': {'ticket_id': 'T-20019', 'created_at': '2026-11-19T10:00:00Z', 'client_id': 'C-079', 'priority': 'P3', 'module': 'finance', 'subject': 'Shelves disagree', 'description': 'Store total is 63 but its shelf totals add to 59. No holds or transfers; receipt totals agree with 63.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'inventory', 'requires_technical_team': False, 'reference_solution': 'No documented answer explains this shelf and store difference. Gather the dated stock views and movement history for functional support without inventing an adjustment.', 'relevant_source_ids': []}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'inventory', 'requires_technical_team': True, 'reference_solution': 'The issue involves a stock discrepancy between the store total and the shelf totals that requires further technical investigation.', 'relevant_source_ids': []}}, {'input': {'ticket_id': 'T-20020', 'created_at': '2026-11-20T10:00:00Z', 'client_id': 'C-080', 'priority': 'P3', 'module': None, 'subject': 'Half day lost', 'description': 'Cancelled half-day leave reduces the balance by another half day. No attendance or pay run yet.', 'attachments_text': None}, 'gold': {'solvable_by_ai': True, 'is_clear': True, 'module': 'hr_payroll', 'requires_technical_team': False, 'reference_solution': 'No documented fix covers this leave cancellation balance. Ask for the leave history and policy and send it to functional support without guessing a balance change.', 'relevant_source_ids': []}, 'predicted_output': {'is_clear': True, 'solvable_by_ai': False, 'module': 'hr_payroll', 'requires_technical_team': False, 'reference_solution': 'We currently do not have documented support procedures or grounded knowledge base information to resolve leave balance discrepancies caused by cancelled half-day leaves. This issue requires further investigation by our support team.', 'relevant_source_ids': []}}]