import tkinter as tk

window = tk.Tk()
window.title("HR Notice Window - Sticky Positions Demo")
window.geometry("600x500")

main_frame = tk.Frame(window)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

welcome_label = tk.Label(
    main_frame, 
    text="Welcome to Employee Registration and Salary Utility System",
    bg="#2c3e50", 
    fg="white", 
    font=("Arial", 11, "bold"),
    padx=20, 
    pady=15
)
welcome_label.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))

for i in range(1, 5):
    main_frame.rowconfigure(i, weight=1)
for i in range(2):
    main_frame.columnconfigure(i, weight=1)

demo_frame = tk.Frame(main_frame, bg="lightgray", height=200, width=500)
demo_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=10)
demo_frame.grid_propagate(False)

for i in range(3):
    demo_frame.rowconfigure(i, weight=1)
for i in range(3):
    demo_frame.columnconfigure(i, weight=1)

label_n = tk.Label(demo_frame, text="N (Top)", bg="lightblue", font=("Arial", 10, "bold"), width=10)
label_n.grid(row=0, column=1, sticky="n", padx=5, pady=5)

label_s = tk.Label(demo_frame, text="S (Bottom)", bg="lightcoral", font=("Arial", 10, "bold"), width=10)
label_s.grid(row=2, column=1, sticky="s", padx=5, pady=5)

label_w = tk.Label(demo_frame, text="W (Left)", bg="lightyellow", font=("Arial", 10, "bold"), width=10)
label_w.grid(row=1, column=0, sticky="w", padx=5, pady=5)

label_e = tk.Label(demo_frame, text="E (Right)", bg="lightgreen", font=("Arial", 10, "bold"), width=10)
label_e.grid(row=1, column=2, sticky="e", padx=5, pady=5)

label_nw = tk.Label(demo_frame, text="NW", bg="#dda0dd", font=("Arial", 10, "bold"), width=8)
label_nw.grid(row=0, column=0, sticky="nw", padx=5, pady=5)

label_se = tk.Label(demo_frame, text="SE", bg="#f0e68c", font=("Arial", 10, "bold"), width=8)
label_se.grid(row=2, column=2, sticky="se", padx=5, pady=5)

label_center = tk.Label(demo_frame, text="CENTER (no sticky)", bg="#87ceeb", font=("Arial", 9))
label_center.grid(row=1, column=1)

info_label = tk.Label(
    main_frame, 
    text="N=Top | S=Bottom | E=Right | W=Left | NW=Top-Left | SE=Bottom-Right",
    bg="#f0f0f0", 
    fg="darkblue", 
    font=("Arial", 9, "bold")
)
info_label.grid(row=2, column=0, columnspan=2, pady=20)

close_btn = tk.Button(
    main_frame, 
    text="Close Window", 
    command=window.destroy,
    bg="#e74c3c", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=25,
    pady=8
)
close_btn.grid(row=3, column=0, columnspan=2, pady=10)

window.mainloop()