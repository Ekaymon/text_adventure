from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Object Creator")
root.geometry("800x600")

n = ttk.Notebook(root)
n.pack(expand=True, fill="both", padx=10, pady=10)

#define all the variables
location_file_path_var = StringVar()
location_name_var = StringVar()
location_x_var = StringVar()
location_y_var = StringVar()
location_north_var = BooleanVar()
location_east_var = BooleanVar()
location_south_var = BooleanVar()
location_west_var = BooleanVar()
location_item_names_var = StringVar()
location_item_locations_var = StringVar()

item_file_path_var = StringVar()
item_name_var = StringVar()
item_description_var = StringVar()
item_location_var = StringVar()

lock_file_path_var = StringVar()
lock_location_var = StringVar()
lock_requirement_var = StringVar()
lock_north_var = BooleanVar()
lock_east_var = BooleanVar()
lock_south_var = BooleanVar()
lock_west_var = BooleanVar()

clear_file_path_var = StringVar()
clear_confirm_var = BooleanVar()

def create_location(description_field: Text):
    file_path = location_file_path_var.get()
    name = location_name_var.get()
    description = description_field.get("1.0", "end-1c")
    x = location_x_var.get()
    y = location_y_var.get()
    north = location_north_var.get()
    east = location_east_var.get()
    south = location_south_var.get()
    west = location_west_var.get()
    item_names = location_item_names_var.get()
    item_locations = location_item_locations_var.get()

    exits = 15

    if north:
        exits -= 1
    if east:
        exits -= 2
    if south:
        exits -= 4
    if west:
        exits -= 8

    new_location = name + "~" + description + "~" + x + "~" + y + "~" + str(exits) + "~" + item_names + "~" + item_locations + "\n"

    file = open(file_path, "a")
    file.write(new_location)

    file.close()

    location_name_var.set("")
    description_field.delete("1.0", "end")
    location_x_var.set("")
    location_y_var.set("")
    location_north_var.set(False)
    location_east_var.set(False)
    location_south_var.set(False)
    location_west_var.set(False)
    location_item_names_var.set("")
    location_item_locations_var.set("")

def create_item():
    file_path = item_file_path_var.get()
    name = item_name_var.get()
    description = item_description_var.get()
    location = item_location_var.get()

    new_item = name + "~" + description + "~" + location + "\n"

    file = open(file_path, "a")
    file.write(new_item)

    file.close()

    item_name_var.set("")
    item_description_var.set("")
    item_location_var.set("")

def create_lock(description_field: Text):
    file_path = lock_file_path_var.get()
    location = lock_location_var.get()
    requirement = lock_requirement_var.get()
    north = lock_north_var.get()
    east = lock_east_var.get()
    south = lock_south_var.get()
    west = lock_west_var.get()

    new_description = description_field.get("1.0", "end-1c")

    exits = 15

    if north:
        exits -= 1
    if east:
        exits -= 2
    if south:
        exits -= 4
    if west:
        exits -= 8

    new_lock = location + "~" + requirement + "~" + str(exits) + "~" + new_description + "~"  "\n"

    file = open(file_path, "a")
    file.write(new_lock)

    file.close()

    lock_location_var.set("")
    lock_requirement_var.set("")
    lock_north_var.set(False)
    lock_east_var.set(False)
    lock_south_var.set(False)
    description_field.delete("1.0", "end")

def clear_file():
    file_path = clear_file_path_var.get()
    confirm = clear_confirm_var.get()

    if ".txt" in file_path:
        if confirm:
            file = open(file_path, "w")
            file.write("")
            file.close()
        else:
            print("You must check the box to wipe a file.")
    else:
        print("THAT IS NOT A TEXT FILE. WILL NOT CLEAR.")

    clear_file_path_var.set("")
    clear_confirm_var.set(False)

def create_locations_tab():
    location_frm = ttk.Frame(n)
    n.add(location_frm, text="LOCATION")

    file_label = ttk.Label(location_frm, text="FILE PATH").grid(column=0, row=0)
    file_field = ttk.Entry(location_frm, textvariable=location_file_path_var).grid(column=1, row=0)

    name_label = ttk.Label(location_frm, text="NAME").grid(column=0, row=1)
    name_field = ttk.Entry(location_frm, textvariable=location_name_var).grid(column=1, row=1)

    description_label = ttk.Label(location_frm, text="DESCRIPTION").grid(column=0, row=2)
    description_field = Text(location_frm, width=40, height=10, wrap="word")
    description_field.grid(column=1, row=2)

    x_label = ttk.Label(location_frm, text="X COORDINATE ").grid(column=0, row=3)
    x_field = ttk.Entry(location_frm, textvariable=location_x_var).grid(column=1, row=3)

    y_label = ttk.Label(location_frm, text="Y COORDINATE ").grid(column=0, row=4)
    y_field = ttk.Entry(location_frm, textvariable=location_y_var).grid(column=1, row=4)

    exits_label = ttk.Label(location_frm, text="EXITS").grid(column=0, row=5)
    north_button = ttk.Checkbutton(location_frm, text="NORTH", variable=location_north_var).grid(column=1, row=5)
    east_button = ttk.Checkbutton(location_frm, text="EAST", variable=location_east_var).grid(column=1, row=6)
    south_button = ttk.Checkbutton(location_frm, text="SOUTH", variable=location_south_var).grid(column=1, row=7)
    west_button = ttk.Checkbutton(location_frm, text="WEST", variable=location_west_var).grid(column=1, row=8)

    items_names_label = ttk.Label(location_frm, text="ITEMS").grid(column=0, row=9)
    items_names_field = ttk.Entry(location_frm, textvariable=location_item_names_var).grid(column=1, row=9)

    items_locations_label = ttk.Label(location_frm, text="LOCATIONS").grid(column=0, row=10)
    items_locations_field = ttk.Entry(location_frm, textvariable=location_item_locations_var).grid(column=1, row=10)

    exit_button = ttk.Button(location_frm, text="EXIT", command=root.destroy).grid(column=0, row=12)

    create_button = ttk.Button(location_frm, text="CREATE", command=lambda: create_location(description_field)).grid(column=0, row=11)

def create_items_tab():
    items_frm = ttk.Frame(n)
    n.add(items_frm, text="ITEM")

    file_label = ttk.Label(items_frm, text="FILE PATH").grid(column=0, row=0)
    file_field = ttk.Entry(items_frm, textvariable=item_file_path_var).grid(column=1, row=0)

    name_label = ttk.Label(items_frm, text="NAME").grid(column=0, row=1)
    name_field = ttk.Entry(items_frm, textvariable=item_name_var).grid(column=1, row=1)

    description_label = ttk.Label(items_frm, text="DESCRIPTION").grid(column=0, row=2)
    description_field = ttk.Entry(items_frm, textvariable=item_description_var).grid(column=1, row=2)

    location_label = ttk.Label(items_frm, text="LOCATION ID").grid(column=0, row=3)
    location_field = ttk.Entry(items_frm, textvariable=item_location_var).grid(column=1, row=3)

    create_button = ttk.Button(items_frm, text="CREATE", command=create_item).grid(column=0, row=4)

    exit_button = ttk.Button(items_frm, text="EXIT", command=root.destroy).grid(column=0, row=5)

def create_locks_tab():
    locks_frm = ttk.Frame(n)
    n.add(locks_frm, text="LOCKS")

    file_label = ttk.Label(locks_frm, text="FILE PATH").grid(column=0, row=0)
    file_field = ttk.Entry(locks_frm, textvariable=lock_file_path_var).grid(column=1, row=0)

    location_label = ttk.Label(locks_frm, text="LOCATION").grid(column=0, row=1)
    location_field = ttk.Entry(locks_frm, textvariable=lock_location_var).grid(column=1, row=1)

    requirement_label = ttk.Label(locks_frm, text="REQUIRED ITEM").grid(column=0, row=2)
    requirement_field = ttk.Entry(locks_frm, textvariable=lock_requirement_var).grid(column=1, row=2)

    exits_label = ttk.Label(locks_frm, text="EXITS").grid(column=0, row=3)
    north_button = ttk.Checkbutton(locks_frm, text="NORTH", variable=lock_north_var).grid(column=1, row=3)
    east_button = ttk.Checkbutton(locks_frm, text="EAST", variable=lock_east_var).grid(column=1, row=4)
    south_button = ttk.Checkbutton(locks_frm, text="SOUTH", variable=lock_south_var).grid(column=1, row=5)
    west_button = ttk.Checkbutton(locks_frm, text="WEST", variable=lock_west_var).grid(column=1, row=6)

    lock_description_label = ttk.Label(locks_frm, text="NEW DESCRIPTION").grid(column=0, row=7)
    lock_description_field = Text(locks_frm, width=40, height=10, wrap="word")
    lock_description_field.grid(column=1, row=7)

    create_button = ttk.Button(locks_frm, text="CREATE", command=lambda: create_lock(lock_description_field)).grid(column=0, row=8)

    exit_button = ttk.Button(locks_frm, text="EXIT", command=root.destroy).grid(column=0, row=9)

def create_clear_tab():
    clear_frm = ttk.Frame(n)
    n.add(clear_frm, text="CLEAR")
    file_label = ttk.Label(clear_frm, text="FILE PATH").grid(column=0, row=0)
    file_field = ttk.Entry(clear_frm, textvariable=clear_file_path_var).grid(column=1, row=0)

    confirm_button = ttk.Checkbutton(clear_frm, text="ARE YOU SURE? THIS WILL WIPE ALL CONTENTS OF THE FILE!", variable=clear_confirm_var).grid(column=0, row=1)

    submit_button = ttk.Button(clear_frm, text="CLEAR FILE", command=clear_file).grid(column=0, row=3)

    exit_button = ttk.Button(clear_frm, text="EXIT", command=root.destroy).grid(column=0, row=8)

create_locations_tab()
create_items_tab()
create_locks_tab()
create_clear_tab()

root.mainloop()