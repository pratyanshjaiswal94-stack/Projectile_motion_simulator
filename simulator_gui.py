
import math
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation

# =====================================
# PHYSICS SIMULATION
# =====================================

def simulate(u, angle, g, air_resistance):

    angle = math.radians(angle)

    ux = u * math.cos(angle)
    uy = u * math.sin(angle)

    dt = 0.01

    x_values = []
    y_values = []

    if not air_resistance:

        flight_time = 2 * uy / g
        height = uy**2 / (2*g)
        distance = ux * flight_time

        t = 0

        while t < flight_time:
            x_values.append(ux*t)
            y_values.append(uy*t - 0.5*g*t**2)
            t += dt

        x_values.append(distance)
        y_values.append(0)

    else:

        mass = 0.145
        rho = 1.225
        Cd = 0.47
        A = 0.0042

        k = rho * Cd * A / (2*mass)

        vx = ux
        vy = uy

        x = 0
        y = 0
        t = 0

        x_values = [0]
        y_values = [0]

        while y >= 0 and t < 100:

            speed = math.sqrt(vx**2 + vy**2)

            ax = -k * speed * vx
            ay = -g - k * speed * vy

            vx_new = vx + ax*dt
            vy_new = vy + ay*dt

            x_new = x + vx_new*dt
            y_new = y + vy_new*dt

            t += dt

            if y_new < 0:
                fraction = y / (y - y_new)
                x_land = x + fraction*(x_new-x)

                x_values.append(x_land)
                y_values.append(0)
                break

            x = x_new
            y = y_new
            vx = vx_new
            vy = vy_new

            x_values.append(x)
            y_values.append(y)

        distance = x_values[-1]
        height = max(y_values)
        flight_time = t

    return x_values, y_values, height, distance, flight_time


# =====================================
# GUI FUNCTIONS
# =====================================


def run_simulation():
    def run_simulation():
      global current_x, current_y

    try:
        u = float(velocity_entry.get())
        angle = float(angle_entry.get())
        g = float(gravity_entry.get())

        if u <= 0 or g <= 0:
            raise ValueError

        if not 0 < angle < 180:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter positive velocity and gravity, and an angle between 0 and 180."
        )
        return

    ax.clear()

    global current_x, current_y

    if compare_var.get():

        # Run both simulations
        x1, y1, h1, r1, t1 = simulate(u, angle, g, False)
        x2, y2, h2, r2, t2 = simulate(u, angle, g, True)

        ax.plot(x1, y1, label="Without air resistance")
        ax.plot(x2, y2, label="With air resistance")

        current_x = x2
        current_y = y2

        result_label.config(
            text=(
                f"WITHOUT AIR RESISTANCE\n"
                f"Maximum Height: {h1:.2f} m\n"
                f"Range: {r1:.2f} m\n"
                f"Flight Time: {t1:.2f} s\n\n"
                f"WITH AIR RESISTANCE\n"
                f"Maximum Height: {h2:.2f} m\n"
                f"Range: {r2:.2f} m\n"
                f"Flight Time: {t2:.2f} s"
            )
        )

    else:

        air = air_var.get()

        x, y, height, distance, flight_time = simulate(
            u, angle, g, air
        )

        current_x = x
        current_y = y

        ax.plot(x, y, label="Projectile trajectory")

        ax.scatter(x[0], y[0], color="green",
                   label="Launch point")

        ax.scatter(x[-1], y[-1], color="red",
                   label="Landing point")

        max_index = y.index(max(y))

        ax.scatter(x[max_index], height,
                   color="orange", label="Maximum height")

        result_label.config(
            text=(
                f"Maximum Height: {height:.2f} m\n"
                f"Horizontal Range: {distance:.2f} m\n"
                f"Flight Time: {flight_time:.2f} s"
            )
        )

    ax.set_xlabel("Horizontal Distance (m)")
    ax.set_ylabel("Vertical Height (m)")
    ax.set_title("Projectile Motion Simulator")

    ax.legend()
    ax.grid()

    ax.relim()
    ax.autoscale_view()

    canvas.draw()

def save_graph():
    try:
        fig.savefig("projectile_trajectory.png", dpi=300)
        messagebox.showinfo(
            "Saved",
            "Graph saved as projectile_trajectory.png"
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))

# =====================================
# MAIN WINDOW
# =====================================

animation = None
current_x = []
current_y = []
current_frame = 0

def play_animation():
    global animation, current_frame

    if len(current_x) == 0:
        messagebox.showwarning(
            "Warning",
            "Run a simulation first."
        )
        return

    if animation is not None:
        animation.event_source.stop()

    current_frame = 0
    ax.clear()

    ax.plot(current_x, current_y, linestyle="--",
            label="Trajectory")

    point, = ax.plot([], [], "ro", markersize=8)

    ax.set_xlabel("Horizontal Distance (m)")
    ax.set_ylabel("Vertical Height (m)")
    ax.set_title("Projectile Motion Animation")
    ax.grid()
    ax.legend()
    ax.set_xlim(min(current_x), max(current_x) + 1)
    ax.set_ylim(0, max(current_y) * 1.15 + 0.1)

    def update(frame):
        point.set_data(
            [current_x[frame]],
            [current_y[frame]]
        )
        return point,

    global_animation = FuncAnimation(
        fig,
        update,
        frames=len(current_x),
        interval=20,
        blit=False,
        repeat=False
    )

    animation = global_animation
    canvas.draw()


def pause_animation():
    if animation is not None:
        animation.event_source.stop()

root = tk.Tk()
root.title("Projectile Motion Simulator")
root.geometry("1050x700")

heading = tk.Label(
    root,
    text="PROJECTILE MOTION SIMULATOR",
    font=("Arial", 20, "bold")
)

heading.pack(pady=15)


# Input panel
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Initial Velocity (m/s)").grid(
    row=0, column=0, padx=10, pady=8
)

velocity_entry = tk.Entry(input_frame)
velocity_entry.grid(row=0, column=1)
velocity_entry.insert(0, "30")

tk.Label(input_frame, text="Launch Angle (degrees)").grid(
    row=1, column=0, padx=10, pady=8
)

angle_entry = tk.Entry(input_frame)
angle_entry.grid(row=1, column=1)
angle_entry.insert(0, "45")

tk.Label(input_frame, text="Gravity (m/s²)").grid(
    row=2, column=0, padx=10, pady=8
)

gravity_entry = tk.Entry(input_frame)
gravity_entry.grid(row=2, column=1)
gravity_entry.insert(0, "9.8")


# Air resistance checkbox
air_var = tk.BooleanVar(value=False)

air_checkbox = tk.Checkbutton(
    input_frame,
    text="Enable Air Resistance",
    variable=air_var
)

compare_var = tk.BooleanVar(value=False)

compare_checkbox = tk.Checkbutton(
    input_frame,
    text="Compare with and without air resistance",
    variable=compare_var
)

compare_checkbox.grid(
    row=4, column=0, columnspan=2, pady=5
)

air_checkbox.grid(
    row=3, column=0, columnspan=2, pady=10
)


# Simulate button
simulate_button = tk.Button(
    root,
    text="SIMULATE",
    command=run_simulation,
    font=("Arial", 12, "bold"),
    padx=20,
    pady=5
)

simulate_button.pack(pady=10)

save_button = tk.Button(
    root,
    text="SAVE GRAPH",
    command=save_graph,
    font=("Arial", 11, "bold")
)

save_button.pack(pady=5)

play_button = tk.Button(
    root,
    text="PLAY ANIMATION",
    command=play_animation,
    font=("Arial", 11, "bold")
)
play_button.pack(pady=5)

pause_button = tk.Button(
    root,
    text="PAUSE ANIMATION",
    command=pause_animation,
    font=("Arial", 11, "bold")
)
pause_button.pack(pady=5)

# Graph
fig, ax = plt.subplots(figsize=(8, 4))

canvas = FigureCanvasTkAgg(fig, master=root)

canvas.get_tk_widget().pack(
    fill=tk.BOTH,
    expand=True,
    padx=20,
    pady=10
)


# Results
result_label = tk.Label(
    root,
    text="Enter values and click SIMULATE",
    font=("Arial", 12),
    justify="left"
)

result_label.pack(pady=10)


# Start application
root.mainloop()
