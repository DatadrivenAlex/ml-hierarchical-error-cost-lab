from collections import Counter


def taxonomy_report(parents, predictions):
    """Each label has a parent, except the one root mapped to None."""
    if sum(parent is None for parent in parents.values()) != 1:
        raise ValueError("exactly one root is required")
    paths = {}
    for label in parents:
        node, chain = label, {}
        while node is not None:
            if node in chain or node not in parents:
                raise ValueError("cycle or missing parent")
            chain[node] = len(chain)
            node = parents[node]
        paths[label] = chain
    counts = Counter()
    for truth, predicted in predictions:
        if truth not in paths or predicted not in paths:
            raise ValueError("unknown label")
        left, right = paths[truth], paths[predicted]
        counts[min(left[node] + right[node] for node in left.keys() & right.keys())] += 1
    total = sum(counts.values())
    return {"samples": total, "accuracy": counts[0]/total if total else None,
            "mean_distance": sum(k*v for k,v in counts.items())/total if total else None,
            "distance_counts": dict(sorted(counts.items()))}


if __name__ == "__main__":
    import json

    print(json.dumps(taxonomy_report({"root":None,"vehicle":"root","nature":"root","car":"vehicle","bus":"vehicle","oak":"nature"}, [("car","bus"),("car","oak"),("oak","oak")]), indent=2))
