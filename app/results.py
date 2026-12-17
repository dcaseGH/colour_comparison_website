def calculate_results(colours, votes, appearances):
    total_votes = len(votes)
    selection_counts = {colour["id"]: 0 for colour in colours}
    for vote in votes:
        selected_id = vote["selected_colour_id"]
        if selected_id in selection_counts:
            selection_counts[selected_id] += 1

    results = []
    for colour in colours:
        colour_id = colour["id"]
        selection_count = selection_counts[colour_id]
        overall_share = round(selection_count / total_votes * 100, 1) if total_votes else 0.0
        appearance_count = appearances.get(colour_id, 0)
        pairwise = round(selection_count / appearance_count * 100, 1) if appearance_count else 0.0
        results.append({
            "id": colour_id,
            "name": colour["name"],
            "hex_value": colour["hex_value"],
            "selection_count": selection_count,
            "overall_selection_share": overall_share,
            "appearances": appearance_count,
            "pairwise_win_percentage": pairwise,
        })
    return results
