import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from tkinter import ttk

class DragDropListbox(tk.Listbox):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.drag_start_index = None
        self.bind("<Button-1>", self.on_drag_start)
        self.bind("<B1-Motion>", self.on_drag_motion)
        self.bind("<ButtonRelease-1>", self.on_drag_release)

    def on_drag_start(self, event):
        self.drag_start_index = self.nearest(event.y)

    def on_drag_motion(self, event):
        if self.drag_start_index is not None:
            current_index = self.nearest(event.y)
            if current_index != self.drag_start_index:
                self.swap_items(self.drag_start_index, current_index)
                self.drag_start_index = current_index

    def on_drag_release(self, event):
        self.drag_start_index = None

    def swap_items(self, idx1, idx2):
        items = list(self.get(0, tk.END))
        items[idx1], items[idx2] = items[idx2], items[idx1]
        for i, item in enumerate(items):
            self.delete(i)
            self.insert(i, item)
        self.selection_clear(0, tk.END)
        self.selection_set(idx2)

root = tk.Tk()
root.title("Smart Billing System")
root.geometry("950x850")
root.configure(bg="#F4F6F8")

cart = []

prices = {
    "Tea": 80, "Coffee": 150, "Daal": 250,
    "Tomato": 450, "Sugar": 200, "Salt": 180,
    "Rice": 320, "Oil": 650, "Milk": 120,
    "Eggs": 180, "Bread": 90, "Butter": 280,
    "Onion": 220, "Potato": 180, "Chilli": 140
}

def update_price(*args):
    item = item_var.get()
    if item in prices:
        price_entry.delete(0, tk.END)
        price_entry.insert(0, prices[item])

def add_to_cart():
    item = item_var.get()
    if item == "Select Item":
        messagebox.showerror("Error", "Please select an item first")
        return
    try:
        price = float(price_entry.get())
        qty = int(quantity_entry.get())
        if qty <= 0:
            raise ValueError
    except:
        messagebox.showerror("Error", "Invalid price or quantity")
        return

    total = price * qty
    cart.append((item, price, qty, total))
    cart_box.insert(tk.END, f"{item:<12}  {price:>6} × {qty:<3} = {total:>8}")

def remove_item():
    selected = cart_box.curselection()
    if not selected:
        messagebox.showwarning("Warning", "No item selected")
        return
    index = selected[0]
    cart_box.delete(index)
    cart.pop(index)

def move_item_up():
    selected = cart_box.curselection()
    if not selected or selected[0] == 0:
        return
    index = selected[0]
    cart_box.swap_items(index, index - 1)
    cart[index], cart[index - 1] = cart[index - 1], cart[index]
    cart_box.selection_set(index - 1)

def move_item_down():
    selected = cart_box.curselection()
    if not selected or selected[0] == cart_box.size() - 1:
        return
    index = selected[0]
    cart_box.swap_items(index, index + 1)
    cart[index], cart[index + 1] = cart[index + 1], cart[index]
    cart_box.selection_set(index + 1)

def generate_bill():
    if not cart:
        messagebox.showerror("Error", "Cart is empty")
        return

    subtotal = sum(item[3] for item in cart)
    try:
        discount = float(discount_entry.get()) if discount_entry.get() else 0
        if discount < 0 or discount > 100:
            discount = 0
    except:
        discount = 0

    tax = subtotal * 0.05
    discount_amount = subtotal * (discount / 100)
    final_total = subtotal + tax - discount_amount

    receipt_box.delete("1.0", tk.END)
    now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    receipt_box.insert(tk.END, "="*55 + "\n")
    receipt_box.insert(tk.END, "         SMART BILL RECEIPT          \n")
    receipt_box.insert(tk.END, "="*55 + "\n\n")
    receipt_box.insert(tk.END, f"Date     : {now}\n")
    if name_entry.get():
        receipt_box.insert(tk.END, f"Customer : {name_entry.get()}\n")
    receipt_box.insert(tk.END, "\n" + "-"*55 + "\n")
    receipt_box.insert(tk.END, f"{'Item':<15} {'Qty':>5} {'Price':>8} {'Total':>10}\n")
    receipt_box.insert(tk.END, "-"*55 + "\n")

    for item in cart:
        receipt_box.insert(tk.END, f"{item[0]:<15} {item[2]:>5} × {item[1]:>6} = {item[3]:>10}\n")

    receipt_box.insert(tk.END, "\n" + "-"*55 + "\n")
    receipt_box.insert(tk.END, f"{'Subtotal':<20} {'Rs':>8} {subtotal:>12.2f}\n")
    receipt_box.insert(tk.END, f"{'Tax (5%)':<20} {'Rs':>8} {tax:>12.2f}\n")
    receipt_box.insert(tk.END, f"{'Discount':<20} {'Rs':>8} {discount_amount:>12.2f}\n")
    receipt_box.insert(tk.END, "="*55 + "\n")
    receipt_box.insert(tk.END, f"{'FINAL TOTAL':<20} {'Rs':>8} {final_total:>12.2f}\n")
    receipt_box.insert(tk.END, "="*55 + "\n\n")
    receipt_box.insert(tk.END, "      Thank you for shopping with us!      \n")
    receipt_box.insert(tk.END, "            Have a great day!              \n")

def clear_all():
    cart.clear()
    cart_box.delete(0, tk.END)
    receipt_box.delete("1.0", tk.END)
    name_entry.delete(0, tk.END)
    discount_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    item_var.set("Select Item")
    price_entry.delete(0, tk.END)

title_label = tk.Label(root, text="🛒 Smart Billing System", font=("Arial", 24, "bold"), bg="#F4F6F8", fg="#2C3E50")
title_label.pack(pady=15)

main_frame = tk.Frame(root, bg="white", padx=25, pady=20, relief="flat", bd=1)
main_frame.pack(padx=20, pady=10, fill="x")

tk.Label(main_frame, text="Customer Name:", font=("Arial", 10), bg="white").grid(row=0, column=0, sticky="w", pady=5)
name_entry = tk.Entry(main_frame, width=30, font=("Arial", 10), relief="solid", bd=1)
name_entry.grid(row=0, column=1, pady=5, padx=10)

tk.Label(main_frame, text="Select Item:", font=("Arial", 10), bg="white").grid(row=1, column=0, sticky="w", pady=5)
item_var = tk.StringVar(value="Select Item")
item_var.trace_add("write", update_price)
item_menu = tk.OptionMenu(main_frame, item_var, "Select Item", *sorted(prices.keys()))
item_menu.config(width=28, font=("Arial", 10), relief="solid", bd=1)
item_menu.grid(row=1, column=1, pady=5, padx=10)

tk.Label(main_frame, text="Price (Rs):", font=("Arial", 10), bg="white").grid(row=2, column=0, sticky="w", pady=5)
price_entry = tk.Entry(main_frame, width=30, font=("Arial", 10), relief="solid", bd=1)
price_entry.grid(row=2, column=1, pady=5, padx=10)

tk.Label(main_frame, text="Quantity:", font=("Arial", 10), bg="white").grid(row=3, column=0, sticky="w", pady=5)
quantity_entry = tk.Entry(main_frame, width=30, font=("Arial", 10), relief="solid", bd=1)
quantity_entry.grid(row=3, column=1, pady=5, padx=10)

tk.Label(main_frame, text="Discount (%):", font=("Arial", 10), bg="white").grid(row=4, column=0, sticky="w", pady=5)
discount_entry = tk.Entry(main_frame, width=30, font=("Arial", 10), relief="solid", bd=1)
discount_entry.grid(row=4, column=1, pady=5, padx=10)

btn_frame = tk.Frame(main_frame, bg="white")
btn_frame.grid(row=5, column=0, columnspan=2, pady=15)

tk.Button(btn_frame, text="➕ Add to Cart", command=add_to_cart, bg="#3498DB", fg="white", 
          font=("Arial", 10, "bold"), width=14, height=2, relief="flat", cursor="hand2").pack(side="left", padx=8)
tk.Button(btn_frame, text="✖ Remove Item", command=remove_item, bg="#E74C3C", fg="white", 
          font=("Arial", 10, "bold"), width=14, height=2, relief="flat", cursor="hand2").pack(side="left", padx=8)

cart_header = tk.Frame(root, bg="#F4F6F8")
cart_header.pack(anchor="w", padx=40, pady=(10,5))
tk.Label(cart_header, text="🛍️ Shopping Cart", font=("Arial", 13, "bold"), bg="#F4F6F8").pack(side="left")
tk.Label(cart_header, text="(Drag items to reorder)", font=("Arial", 9), bg="#F4F6F8", fg="#7F8C8D").pack(side="left", padx=10)

cart_box = DragDropListbox(root, width=85, height=8, font=("Consolas", 10), selectbackground="#3498DB", 
                           relief="solid", bd=1, selectmode=tk.SINGLE)
cart_box.pack(pady=5, padx=40)

move_frame = tk.Frame(root, bg="#F4F6F8")
move_frame.pack(pady=5)
tk.Button(move_frame, text="↑ Move Up", command=move_item_up, bg="#95A5A6", fg="white", 
          font=("Arial", 9), width=10, relief="flat", cursor="hand2").pack(side="left", padx=5)
tk.Button(move_frame, text="↓ Move Down", command=move_item_down, bg="#95A5A6", fg="white", 
          font=("Arial", 9), width=10, relief="flat", cursor="hand2").pack(side="left", padx=5)

action_frame = tk.Frame(root, bg="#F4F6F8")
action_frame.pack(pady=10)

tk.Button(action_frame, text="🧾 Generate Bill", command=generate_bill, bg="#2ECC71", fg="white", 
          font=("Arial", 11, "bold"), width=18, height=2, relief="flat", cursor="hand2").pack(side="left", padx=15)
tk.Button(action_frame, text="🗑 Clear All", command=clear_all, bg="#95A5A6", fg="white", 
          font=("Arial", 11, "bold"), width=15, height=2, relief="flat", cursor="hand2").pack(side="left", padx=15)

tk.Label(root, text="📄 Receipt Preview", font=("Arial", 13, "bold"), bg="#F4F6F8").pack(anchor="w", padx=40, pady=(10,5))
receipt_box = tk.Text(root, width=87, height=14, font=("Consolas", 9), bg="#FAFAFA", relief="solid", bd=1)
receipt_box.pack(pady=8, padx=40)

root.mainloop()