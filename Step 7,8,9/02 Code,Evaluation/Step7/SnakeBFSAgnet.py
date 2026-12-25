
from collections import deque


class SnakeBFSAgent:

    def __init__(self):
        self.actions = [
            (0, -1),  # بالا
            (0, 1),   # پایین
            (-1, 0),  # چپ
            (1, 0)    # راست
        ]

    def get_action(self, snake, apple, width, height):

        head = snake[0]

        queue = deque()
        queue.append((head, []))

        visited = {head}

        blocked = set(snake[:-1])

        while queue:

            position, path = queue.popleft()

            if position == apple:
                if path:
                    return path[0]
                return None

            for dx, dy in self.actions:

                next_pos = (
                    position[0] + dx,
                    position[1] + dy
                )

                x, y = next_pos

                if not (0 <= x < width and 0 <= y < height):
                    continue

                if next_pos in blocked:
                    continue

                if next_pos in visited:
                    continue

                visited.add(next_pos)

                queue.append((
                    next_pos,
                    path + [(dx, dy)]
                ))

        return None
