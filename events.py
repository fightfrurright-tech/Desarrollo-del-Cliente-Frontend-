import tkinter as tk

# Main window
root = tk.Tk()
root.title("Python Event Demo")
root.geometry("400x300")

# State variable
message = tk.StringVar()
message.set("Waiting for food...")

# ---------- Event handlers ----------

# Click event
def on_click():
    message.set("Click event: banana was clicked")

# Change event
def on_change(*args):
    current = text_var.get()
    message.set(f"Change event: Text changed to '{current}'")

# Submit event
def on_submit():
    user_input = text_var.get()
    message.set(f"Submit event: Submitted '{user_input}'")

# Keyup event
def on_keyup(event):
    message.set(f"Keyup event: Released '{event.keysym}'")

# Custom event
def on_custom(event):
    message.set("Custom event: Application-defined event triggered")


# ---------- Widgets ----------

label = tk.Label(root, textvariable=message, wraplength=350)
label.pack(pady=10)

text_var = tk.StringVar()

entry = tk.Entry(root, textvariable=text_var)
entry.pack(pady=10)

button_click = tk.Button(
    root,
    text="Click Me",
    command=on_click
)
button_click.pack()

button_submit = tk.Button(
    root,
    text="Submit",
    command=on_submit
)
button_submit.pack(pady=10)

button_custom = tk.Button(
    root,
    text="Trigger Custom Event",
    command=lambda: root.event_generate("<<MyCustomEvent>>")
)
button_custom.pack()

# ---------- Bind events ----------

# Change event (fires whenever text changes)
text_var.trace_add("write", on_change)

# Keyup event
entry.bind("<KeyRelease>", on_keyup)

# Custom event binding
root.bind("<<MyCustomEvent>>", on_custom)

root.mainloop()