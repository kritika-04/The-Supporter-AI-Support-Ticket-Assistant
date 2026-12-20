import json


def calculate_evaluation_metrics(predictions, ground_truth_list):
    total_tickets = len(ground_truth_list)

    correct_solvability = 0
    clarity_tp, clarity_fp, clarity_fn = 0, 0, 0
    tech_tp, tech_fp, tech_fn = 0, 0, 0
    citation_hits = 0
    total_cost = 0.0

    # Map ground truth by ticket_id for fast lookup
    gt_map = {gt["ticket_id"]: gt for gt in ground_truth_list}

    for pred in predictions:
        tid = pred["ticket_id"]
        gt = gt_map.get(tid)
        if not gt:
            continue

        # 1. Solvability Accuracy (R1)
        if pred["is_support_request"] == gt["is_support_request"]:
            correct_solvability += 1

        # 2. Clarity F1 (R2 - Target: is_incomplete == True)
        pred_inc = pred["is_incomplete"]
        gt_inc = gt["is_incomplete"]
        if pred_inc and gt_inc:
            clarity_tp += 1
        elif pred_inc and not gt_inc:
            clarity_fp += 1
        elif not pred_inc and gt_inc:
            clarity_fn += 1

        # 3. Technical Routing F1 (R4 - Target: requires_developer == True)
        pred_dev = pred["requires_developer"]
        gt_dev = gt["requires_developer"]
        if pred_dev and gt_dev:
            tech_tp += 1
        elif pred_dev and not gt_dev:
            tech_fp += 1
        elif not pred_dev and gt_dev:
            tech_fn += 1

        # 4. Citation Hit Rate (R3)
        gt_source = gt.get("expected_source_id")
        if gt_source and gt_source in pred.get("sources_used", []):
            citation_hits += 1

        # 5. Cost Tracking (R8)
        total_cost += pred.get("cost_usd", 0.0)

    # Helper function for F1 Score
    def compute_f1(tp, fp, fn):
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        return (
            (2 * precision * recall) / (precision + recall)
            if (precision + recall) > 0
            else 0.0
        )

    # Construct final metrics dictionary
    metrics = {
        "solvability_accuracy": round(
            correct_solvability / total_tickets, 4
        ),
        "clarity_f1": round(compute_f1(clarity_tp, clarity_fp, clarity_fn), 4),
        "technical_routing_f1": round(
            compute_f1(tech_tp, tech_fp, tech_fn), 4
        ),
        "citation_hit_rate": round(citation_hits / total_tickets, 4),
        "avg_cost_usd_per_ticket": round(total_cost / total_tickets, 6),
    }

    return metrics