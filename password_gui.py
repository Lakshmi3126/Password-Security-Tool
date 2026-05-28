import tkinter as tk
from password_checker import *

# ---------------- CHECK PASSWORD ---------------- #

def gui_check_password(event=None):
    password = password_entry.get()
    result = check_password(password)

    if "error" in result:
        result_box.config(state="normal")
        result_box.config(fg="red")
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, result["error"])
        result_box.config(state="disabled")

        return

    strength = result["strength"]

    # ---------------- STRENGTH COLORS ---------------- #

    if strength == "Very Weak":
        color = "red"

    elif strength == "Weak":
        color = "orange"

    elif strength == "Medium":
        color = "yellow"

    else:
        color = "#00ff88"


    suggestions_text = ""

    if result["suggestions"]:

        suggestions_text = "\nSuggestions:\n"

        for item in result["suggestions"]:

            suggestions_text += f"• {item}\n"

    final_text = (
        f"Strength: {result['strength']}\n\n"
        f"Entropy: {result['entropy']} bits\n\n"
        f"Crack Time: {result['crack_time']}\n"
        f"{suggestions_text}"
    )

    result_box.config(state="normal")
    result_box.config(fg=color)

    result_box.delete("1.0", tk.END)

    result_box.insert(tk.END, final_text)

    result_box.config(state="disabled")


# ---------------- GENERATE PASSWORD ---------------- #

def gui_generate_password():

    length = length_slider.get()

    password = generate_password(length)

    password_entry.delete(0, tk.END)

    password_entry.insert(0, password)

    gui_check_password()


# ---------------- SHOW / HIDE PASSWORD ---------------- #

def toggle_password():

    if password_entry.cget("show") == "*":

        password_entry.config(show="")

        show_button.config(text="Hide Password")

    else:

        password_entry.config(show="*")

        show_button.config(text="Show Password")


# ---------------- COPY PASSWORD ---------------- #

def copy_password():

    password = password_entry.get()

    window.clipboard_clear()

    window.clipboard_append(password)

    copied_label.config(text="Password Copied!")


# ---------------- CLEAR ---------------- #

def clear_all():

    password_entry.delete(0, tk.END)

    result_box.config(state="normal")

    result_box.delete("1.0", tk.END)

    result_box.config(state="disabled")

    copied_label.config(text="")


#

# ---------------- main_frame ---------------- #

window = tk.Tk()

window.title("Password Security Tool")

window.geometry("700x700")

window.configure(bg="#1e1e1e")


# ---------------- MAIN CANVAS ---------------- #

main_canvas = tk.Canvas(
    window,
    bg="#1e1e1e",
    highlightthickness=0
)

main_canvas.pack(
    side="left",
    fill="both",
    expand=True
)


# ---------------- MAIN SCROLLBAR ---------------- #

main_scrollbar = tk.Scrollbar(
    window,
    orient="vertical",
    command=main_canvas.yview
)

main_scrollbar.pack(
    side="right",
    fill="y"
)

main_canvas.configure(
    yscrollcommand=main_scrollbar.set
)


# ---------------- MAIN FRAME ---------------- #

main_frame = tk.Frame(
    main_canvas,
    bg="#1e1e1e"
)

main_canvas.create_window(
    (0, 0),
    window=main_frame,
    anchor="nw"
)


# ---------------- UPDATE SCROLL REGION ---------------- #

def on_configure(event):

    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )

main_frame.bind(
    "<Configure>",
    on_configure
)


# ---------------- MOUSE WHEEL SUPPORT ---------------- #

def mouse_scroll(event):

    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

main_frame.bind_all("<MouseWheel>", mouse_scroll)

# ---------------- TITLE ---------------- #

title_label = tk.Label(
    main_frame,
    text="Password Security Tool",
    font=("Arial", 24, "bold"),
    fg="#00ff88",
    bg="#1e1e1e"
)

title_label.pack(pady=20)


# ---------------- PASSWORD ENTRY ---------------- #

password_entry = tk.Entry(
    main_frame,
    width=35,
    font=("Arial", 14),
    show="*",
    bg="#2d2d2d",
    fg="white",
    insertbackground="white",
    relief="flat"
)

password_entry.pack(pady=10)


# ---------------- REAL-TIME CHECKING ---------------- #

password_entry.bind("<KeyRelease>", gui_check_password)


# ---------------- SHOW BUTTON ---------------- #

show_button = tk.Button(
    main_frame,
    text="Show Password",
    command=toggle_password,
    bg="#444444",
    fg="white",
    width=18,
    relief="flat"
)

show_button.pack(pady=5)


# ---------------- PASSWORD LENGTH SLIDER ---------------- #

slider_label = tk.Label(
    main_frame,
    text="Password Length",
    font=("Arial", 12),
    fg="white",
    bg="#1e1e1e"
)

slider_label.pack(pady=10)


length_slider = tk.Scale(
    main_frame,
    from_=4,
    to=32,
    orient="horizontal",
    bg="#1e1e1e",
    fg="white",
    troughcolor="#333333",
    highlightthickness=0,
    length=250
)

length_slider.set(12)

length_slider.pack()


# ---------------- BUTTONS ---------------- #

# ---------------- BUTTON FRAME 1 ---------------- #

button_frame_1 = tk.Frame(
    main_frame,
    bg="#1e1e1e"
)

button_frame_1.pack(pady=10)


# ---------------- CHECK BUTTON ---------------- #

check_button = tk.Button(
    button_frame_1,
    text="Check Password",
    command=gui_check_password,
    bg="#00aa66",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    cursor="hand2"
)

check_button.pack(
    side="left",
    padx=10
)


# ---------------- GENERATE BUTTON ---------------- #

generate_button = tk.Button(
    button_frame_1,
    text="Generate Password",
    command=gui_generate_password,
    bg="#0066cc",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    cursor="hand2"
)

generate_button.pack(
    side="left",
    padx=10
)


# ---------------- BUTTON FRAME 2 ---------------- #

button_frame_2 = tk.Frame(
    main_frame,
    bg="#1e1e1e"
)

button_frame_2.pack(pady=10)


# ---------------- COPY BUTTON ---------------- #

copy_button = tk.Button(
    button_frame_2,
    text="Copy Password",
    command=copy_password,
    bg="#8844ff",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    cursor="hand2"
)

copy_button.pack(
    side="left",
    padx=10
)


# ---------------- CLEAR BUTTON ---------------- #

clear_button = tk.Button(
    button_frame_2,
    text="Clear",
    command=clear_all,
    bg="#aa3333",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    cursor="hand2"
)

clear_button.pack(
    side="left",
    padx=10
)


# ---------------- COPY MESSAGE ---------------- #

copied_label = tk.Label(
    main_frame,
    text="",
    font=("Arial", 10),
    fg="#00ff88",
    bg="#1e1e1e"
)

copied_label.pack()


# # ---------------- RESULT BOX ---------------- #

# result_box = tk.Label(
#     main_frame,
#     text="",
#     font=("Arial", 12),
#     fg="white",
#     bg="#2d2d2d",
#     width=45,
#     height=12,
#     justify="left",
#     anchor="nw",
#     padx=15,
#     pady=15
# )

# result_box.pack(pady=20)

# ---------------- RESULT FRAME ---------------- #

result_frame = tk.Frame(
    main_frame,
    bg="#1e1e1e"
)

result_frame.pack(pady=20)


# ---------------- SCROLLBAR ---------------- #

scrollbar = tk.Scrollbar(result_frame)

scrollbar.pack(side="right", fill="y")


# ---------------- RESULT TEXT BOX ---------------- #

result_box = tk.Text(
    result_frame,
    width=55,
    height=12,
    bg="#2d2d2d",
    fg="#00ff88",
    font=("Arial", 12),
    yscrollcommand=scrollbar.set,
    wrap="word",
    relief="flat",
    padx=10,
    pady=10,
)

result_box.pack(side="left")


scrollbar.config(command=result_box.yview)
result_box.config(state="disabled")

footer_label = tk.Label(
    main_frame,
    text="Built with Python & Tkinter",
    font=("Arial", 9),
    fg="gray",
    bg="#1e1e1e"
)

footer_label.pack(pady=10)
# ---------------- MAIN LOOP ---------------- #

window.mainloop()
