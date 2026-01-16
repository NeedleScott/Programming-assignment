import tkinter as tk
from tkinter import messagebox

# Configuration
GAMES = 5
MIN_SCORE = 0
MAX_SCORE = 10

# Teams and Individuals
teams = {
    "Team 1": ["Lennox", "Jack", "Daniel", "Harry", "Alex"],
    "Team 2": ["Charlie", "Josh", "Liam", "Ryan", "Sam"],
    "Team 3": ["Alex", "Jordan", "Taylor", "Morgan", "Casey"],
    "Team 4": ["Sam", "Riley", "Jamie", "Cameron", "Quinn"],
    "Team 5": ["Avery", "Logan", "Parker", "Peter", "Zack"]
}

individuals = [
    "Alex", "Jordan", "Taylor", "Morgan", "Casey",
    "Sam", "Riley", "Jamie", "Cameron", "Quinn",
    "Avery", "Logan", "Parker", "Dakota", "Reese",
    "Hayden", "Blake", "Emerson", "Finley", "Rowan"
]

team_list = list(teams.keys())
individual_list = individuals

team_scores = {}
individual_scores = {}

# Tkinter setup
root = tk.Tk()
root.title("Score Tracking System")
root.geometry("540x440")

# Utilities
def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

def validate_spinboxes(spinboxes):
    scores = []
    for sb in spinboxes:
        try:
            value = int(sb.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Scores must be numbers.")
            return None

        if not (MIN_SCORE <= value <= MAX_SCORE):
            messagebox.showerror(
                "Score Out of Range",
                f"Scores must be between {MIN_SCORE} and {MAX_SCORE}."
            )
            return None

        scores.append(value)
    return scores

def bind_enter_to_next(widgets):
    for i, widget in enumerate(widgets):
        widget.bind(
            "<Return>",
            lambda e, idx=i: (
                widgets[idx + 1].focus_set()
                if idx + 1 < len(widgets) else None
            )
        )

# Team scoring
def team_scoring():
    clear_window()

    tk.Label(root, text="Team Scoring", font=("Arial", 16)).pack(pady=10)

    team_var = tk.StringVar(value=team_list[0])
    index = tk.IntVar(value=0)
    spinboxes = []

    def load_scores():
        for sb in spinboxes:
            sb.delete(0, tk.END)
            sb.insert(0, "0")

        if team_var.get() in team_scores:
            for sb, score in zip(spinboxes, team_scores[team_var.get()]):
                sb.delete(0, tk.END)
                sb.insert(0, score)

        spinboxes[0].focus_set()

    def set_team(i):
        i %= len(team_list)
        index.set(i)
        team_var.set(team_list[i])
        load_scores()

    nav = tk.Frame(root)
    nav.pack()

    tk.Button(nav, text="◀ Previous", command=lambda: set_team(index.get() - 1)).pack(side="left")
    tk.Label(nav, textvariable=team_var, width=20).pack(side="left", padx=10)
    tk.Button(nav, text="Next ▶", command=lambda: set_team(index.get() + 1)).pack(side="left")

    for i in range(GAMES):
        frame = tk.Frame(root)
        frame.pack()
        tk.Label(frame, text=f"Game {i+1}:").pack(side="left")
        sb = tk.Spinbox(frame, from_=MIN_SCORE, to=MAX_SCORE, width=6)
        sb.pack(side="left")
        sb.delete(0, tk.END)
        sb.insert(0, "0")
        spinboxes.append(sb)

    bind_enter_to_next(spinboxes)
    load_scores()

    def save(event=None):
        scores = validate_spinboxes(spinboxes)
        if scores is not None:
            team_scores[team_var.get()] = scores
            messagebox.showinfo("Saved", f"{team_var.get()} updated")

    # Hotkeys
    root.bind("<Right>", lambda e: set_team(index.get() + 1))
    root.bind("<Left>", lambda e: set_team(index.get() - 1))
    root.bind("<Control-s>", save)

    tk.Button(root, text="Save / Update (Ctrl+S)", width=25, command=save).pack(pady=10)
    tk.Button(root, text="Back", width=25, command=main_menu).pack()

# Individual scoring
def individual_scoring():
    clear_window()

    tk.Label(root, text="Individual Scoring", font=("Arial", 16)).pack(pady=10)

    person_var = tk.StringVar(value=individual_list[0])
    index = tk.IntVar(value=0)
    spinboxes = []

    def load_scores():
        for sb in spinboxes:
            sb.delete(0, tk.END)
            sb.insert(0, "0")

        if person_var.get() in individual_scores:
            for sb, score in zip(spinboxes, individual_scores[person_var.get()]):
                sb.delete(0, tk.END)
                sb.insert(0, score)

        spinboxes[0].focus_set()

    def set_person(i):
        i %= len(individual_list)
        index.set(i)
        person_var.set(individual_list[i])
        load_scores()

    nav = tk.Frame(root)
    nav.pack()

    tk.Button(nav, text="◀ Previous", command=lambda: set_person(index.get() - 1)).pack(side="left")
    tk.Label(nav, textvariable=person_var, width=20).pack(side="left", padx=10)
    tk.Button(nav, text="Next ▶", command=lambda: set_person(index.get() + 1)).pack(side="left")

    for i in range(GAMES):
        frame = tk.Frame(root)
        frame.pack()
        tk.Label(frame, text=f"Game {i+1}:").pack(side="left")
        sb = tk.Spinbox(frame, from_=MIN_SCORE, to=MAX_SCORE, width=6)
        sb.pack(side="left")
        sb.delete(0, tk.END)
        sb.insert(0, "0")
        spinboxes.append(sb)

    bind_enter_to_next(spinboxes)
    load_scores()

    def save(event=None):
        scores = validate_spinboxes(spinboxes)
        if scores is not None:
            individual_scores[person_var.get()] = scores
            messagebox.showinfo("Saved", f"{person_var.get()} updated")

    root.bind("<Right>", lambda e: set_person(index.get() + 1))
    root.bind("<Left>", lambda e: set_person(index.get() - 1))
    root.bind("<Control-s>", save)

    tk.Button(root, text="Save / Update (Ctrl+S)", width=25, command=save).pack(pady=10)
    tk.Button(root, text="Back", width=25, command=main_menu).pack()

# Rankings
def show_rankings():
    clear_window()

    tk.Label(root, text="Final Rankings", font=("Arial", 16)).pack(pady=10)
    text = tk.Text(root, height=15, width=55)
    text.pack()

    text.insert(tk.END, "--- Team Rankings ---\n")
    for i, (team, scores) in enumerate(
        sorted(team_scores.items(), key=lambda x: sum(x[1]), reverse=True), 1
    ):
        text.insert(tk.END, f"{i}. {team}: {sum(scores)}\n")

    text.insert(tk.END, "\n--- Individual Rankings ---\n")
    for i, (person, scores) in enumerate(
        sorted(individual_scores.items(), key=lambda x: sum(x[1]), reverse=True), 1
    ):
        text.insert(tk.END, f"{i}. {person}: {sum(scores)}\n")

    text.config(state="disabled")
    tk.Button(root, text="Back", command=main_menu).pack(pady=10)

# Main menu
def main_menu(event=None):
    clear_window()
    root.unbind("<Left>")
    root.unbind("<Right>")
    root.unbind("<Control-s>")

    tk.Label(root, text="Score Tracking System", font=("Arial", 18)).pack(pady=20)
    tk.Button(root, text="Enter / Edit Team Scores (Ctrl+T)", width=35, command=team_scoring).pack(pady=5)
    tk.Button(root, text="Enter / Edit Individual Scores (Ctrl+I)", width=35, command=individual_scoring).pack(pady=5)
    tk.Button(root, text="View Rankings (Ctrl+R)", width=35, command=show_rankings).pack(pady=5)
    tk.Button(root, text="Exit (Ctrl+Q)", width=35, command=root.quit).pack(pady=20)

# Hotkeys
root.bind("<Control-t>", lambda e: team_scoring())
root.bind("<Control-i>", lambda e: individual_scoring())
root.bind("<Control-r>", lambda e: show_rankings())
root.bind("<Control-q>", lambda e: root.quit())


main_menu()
root.mainloop()