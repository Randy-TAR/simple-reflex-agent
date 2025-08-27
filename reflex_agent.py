import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time

# define the 2x2 env
envment = {
    "Room1": "Clean",
    "Room2": "Dirty",
    "Room3": "Clean",
    "Room4": "Dirty"
}

# Mapping the grid position
room_positions = {
    "Room1": (0, 1), # Top-left
    "Room2": (1, 1), # Top-right
    "Room3": (0, 0), # Bottom-left
    "Room4": (1, 0)  # Bottom-right
}

rooms = list(envment.keys())
agent_index = 0

def reflex_agent(state):
    if state == "Dirty":
        return "Cleaning"
    else:
        return "Move"

# Function to draw the environment once
def draw_envment(env, agent_pos, ax):
    ax.clear()  # Clear the previous plot content
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Agent in {rooms[agent_pos]}")

    for room, pos in room_positions.items():
        x, y = pos
        color = 'red' if env[room] == "Dirty" else 'green'
        rect = patches.Rectangle((x, y), 1, 1, facecolor=color, edgecolor='black')
        ax.add_patch(rect)
        ax.text(x + 0.5, y + 0.5, room, ha='center', va='center', color='white', fontsize=10)

    # Draw agent
    agent_x, agent_y = room_positions[rooms[agent_pos]]
    agent_patch = patches.Circle((agent_x + 0.5, agent_y + 0.5), 0.2, color='blue')
    ax.add_patch(agent_patch)

# Set up the figure and axis outside the loop
fig, ax = plt.subplots(figsize=(6, 6))
plt.ion()  # Turn on interactive mode for live updates

# Run simulation
steps = 10  # A reasonable number of steps for the simulation
for step in range(steps):
    current_room = rooms[agent_index]
    state = envment[current_room]
    action = reflex_agent(state)

    draw_envment(envment, agent_index, ax)
    ax.set_title(f"Step {step + 1} - Agent in {current_room} - Action: {action}")
    plt.draw()
    plt.pause(1)  # Pause for 1 second

    if action == "Cleaning":
        envment[current_room] = "Clean"
    else:
        agent_index = (agent_index + 1) % len(rooms)

plt.ioff()  # Turn off interactive mode
plt.show()  # Keep the final plot window open
print("Simulation completed")