import tkinter as tk
from collections import deque
from PIL import Image, ImageTk

# -----------------------------
# Parking System Data
# -----------------------------
capacity = 4
parking = {}              # car_number : True
waiting_queue = deque()

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Smart Parking System")
root.geometry("600x400")

# -----------------------------
# Load Images
# -----------------------------
car_img = ImageTk.PhotoImage(Image.open("images/car.png").resize((70, 70)))
empty_img = ImageTk.PhotoImage(Image.open("images/empty.png").resize((70, 70)))

# -----------------------------
# Create Parking Slots
# -----------------------------
slots = []

frame_slots = tk.Frame(root)
frame_slots.pack(pady=20)

for i in range(capacity):
    label = tk.Label(frame_slots, image=empty_img)
    label.grid(row=0, column=i, padx=10)
    slots.append(label)

# -----------------------------
# Functions
# -----------------------------
def update_display():
    parked_cars = list(parking.keys())

    for i in range(capacity):
        if i < len(parked_cars):
            slots[i].config(image=car_img)
        else:
            slots[i].config(image=empty_img)

    waiting_label.config(text="Waiting: " + ", ".join(waiting_queue))


def park_car():
    car = entry.get().strip()

    if not car:
        status_label.config(text="Enter car number!", fg="red")
        return

    if car in parking:
        status_label.config(text="Car already parked!", fg="orange")
        return

    if len(parking) < capacity:
        parking[car] = True
        status_label.config(text=f"{car} parked", fg="green")
    else:
        waiting_queue.append(car)
        status_label.config(text=f"{car} added to waiting", fg="blue")

    entry.delete(0, tk.END)
    update_display()


def remove_car():
    if not parking:
        status_label.config(text="Parking Empty!", fg="red")
        return

    # Remove first parked car (FIFO simulation)
    car = list(parking.keys())[0]
    del parking[car]

    status_label.config(text=f"{car} removed", fg="green")

    # Move waiting car into parking
    if waiting_queue:
        next_car = waiting_queue.popleft()
        parking[next_car] = True
        status_label.config(text=f"{car} removed, {next_car} parked", fg="green")

    update_display()


def search_car():
    car = entry.get().strip()

    if car in parking:
        status_label.config(text=f"{car} is parked", fg="green")
    elif car in waiting_queue:
        status_label.config(text=f"{car} in waiting queue", fg="blue")
    else:
        status_label.config(text="Car not found", fg="red")

# -----------------------------
# Input & Buttons
# -----------------------------
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Park Car", width=15, command=park_car).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Remove Car", width=15, command=remove_car).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Search Car", width=15, command=search_car).grid(row=0, column=2, padx=5)

# -----------------------------
# Status Labels
# -----------------------------
status_label = tk.Label(root, text="", font=("Arial", 12))
status_label.pack(pady=5)

waiting_label = tk.Label(root, text="Waiting: ", font=("Arial", 10))
waiting_label.pack()

# -----------------------------
# Run GUI
# -----------------------------
update_display()
root.mainloop()