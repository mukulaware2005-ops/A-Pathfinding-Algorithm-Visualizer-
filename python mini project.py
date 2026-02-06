#Biggning of our program 
import pygame
import heapq
import time

# Define constants
WIDTH = 800
HEIGHT = 800
GRID_SIZE = 40
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Directions for moving in grid
MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.g = float('inf')  # cost from start node
        self.h = float('inf')  # heuristic cost to goal
        self.f = float('inf')  # f = g + h
        self.parent = None
        self.wall = False

    def __lt__(self, other):
        return self.f < other.f

    def __repr__(self):
        return f"Node({self.x}, {self.y})"

class AStar:
    def __init__(self, grid):
        self.grid = grid
        self.open_set = []
        self.closed_set = set()
        self.start_node = None
        self.end_node = None
        self.path = []

    def heuristics(self, node):
        return abs(node.x - self.end_node.x) + abs(node.y - self.end_node.y)

    def reconstruct_path(self):
        current = self.end_node
        while current.parent:
            self.path.append(current)
            current = current.parent
        self.path.reverse()  # To get the path from start to end

    def run(self, start, end, window):
        self.start_node = start
        self.end_node = end
        start.g = 0
        start.h = self.heuristics(start)
        start.f = start.g + start.h
        heapq.heappush(self.open_set, start)

        while self.open_set:
            current = heapq.heappop(self.open_set)
            
            if current == end:  # If the goal is found, reconstruct the path
                self.reconstruct_path()
                return True

            self.closed_set.add(current)

            for move in MOVES:
                nx, ny = current.x + move[0], current.y + move[1]

                # Check if the neighbor is within the grid bounds
                if nx < 0 or ny < 0 or nx >= len(self.grid) or ny >= len(self.grid[0]):
                    continue

                neighbor = self.grid[nx][ny]
                if neighbor.wall or neighbor in self.closed_set:
                    continue

                tentative_g = current.g + 1
                if tentative_g < neighbor.g:
                    neighbor.g = tentative_g
                    neighbor.h = self.heuristics(neighbor)
                    neighbor.f = neighbor.g + neighbor.h
                    neighbor.parent = current
                    if neighbor not in self.open_set:
                        heapq.heappush(self.open_set, neighbor)

            # Add a small delay for visualization purposes
            time.sleep(0.05)
            window.fill(BLACK)
            draw_grid(window, self.grid, self.path, start, end)
            pygame.display.flip()

        return False

def draw_grid(window, grid, path=[], start=None, end=None):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            node = grid[row][col]
            color = WHITE
            if node.wall:
                color = BLACK
            elif node in path:
                color = YELLOW  # Path color
            pygame.draw.rect(window, color, (col * GRID_SIZE, row * GRID_SIZE, GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(window, WHITE, (col * GRID_SIZE, row * GRID_SIZE, GRID_SIZE, GRID_SIZE), 1)

    if start:
        pygame.draw.rect(window, GREEN, (start.y * GRID_SIZE, start.x * GRID_SIZE, GRID_SIZE, GRID_SIZE))
    if end:
        pygame.draw.rect(window, RED, (end.y * GRID_SIZE, end.x * GRID_SIZE, GRID_SIZE, GRID_SIZE))

def main():
    pygame.init()
    window = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("A* Pathfinding")

    # Create the grid
    rows = HEIGHT // GRID_SIZE
    cols = WIDTH // GRID_SIZE
    grid = [[Node(x, y) for y in range(cols)] for x in range(rows)]

    start = None
    end = None
    astar = AStar(grid)
    path = []

    # Main loop
    running = True
    drawing_wall = False
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                row, col = y // GRID_SIZE, x // GRID_SIZE
                node = grid[row][col]

                # Set start point
                if event.button == 1:  # Left click
                    if not start:
                        start = node
                    else:
                        start.wall = False
                        start = node

                # Set end point
                elif event.button == 3:  # Right click
                    if not end:
                        end = node
                    else:
                        end.wall = False
                        end = node

                # Toggle walls
                if event.button == 2:  # Middle click
                    node.wall = not node.wall

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and start and end:  # Press 'R' to run A* algorithm
                    astar.run(start, end, window)
                    path = astar.path
                if event.key == pygame.K_c:  # Press 'C' to clear grid
                    # Clear the grid
                    for row in grid:
                        for node in row:
                            node.wall = False
                    start = None
                    end = None
                    path = []

        # Draw everything
        window.fill(BLACK)
        draw_grid(window, grid, path, start, end)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()




