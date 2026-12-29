from collections import defaultdict, deque


def build_adjacency_list(connections: list[str]) -> defaultdict[str, list[str]]:
    adjacency: defaultdict[str, list[str]] = defaultdict(list)
    for c in connections:
        first, seconds = c.split("-")
        seconds = seconds.split(",")
        for s in seconds:
            adjacency[first].append(s)
            adjacency[s].append(first)

    return adjacency


def get_corners_distances(
    connections: list[str],
) -> tuple[list[str], defaultdict[str, list[int]]]:
    adjacency = build_adjacency_list(connections)
    corners = [k for k, v in adjacency.items() if len(v) == 2]

    distances: defaultdict[str, list[int]] = defaultdict(list)
    for c in corners:
        q = deque([(c, 0)])
        visited: set[str] = set()
        while len(q) > 0:
            node, dist = q.popleft()
            for neighbor in adjacency[node]:
                if neighbor in visited:
                    continue

                distances[neighbor].append(dist + 1)
                q.append((neighbor, dist + 1))
                visited.add(neighbor)

    return corners, distances


def part1(distances: defaultdict[str, list[int]]) -> str:
    for node, dists in distances.items():
        if all(d == dists[0] for d in dists):
            return node

    return ""


if __name__ == "__main__":
    with open("data/day6.txt") as f:
        connections = [l.strip() for l in f.readlines()]

    sample_input = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
    ]
    sample_corners, sample_distances = get_corners_distances(sample_input)
    assert (part1(sample_distances)) == "6"

    corners, distances = get_corners_distances(connections)
    print(part1(distances))
