import tkinter as tk

def calculate():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        op = operator_var.get()

        if op == "add":
            result_var.set(a + b)
        elif op == "sub":
            result_var.set(a - b)
        elif op == "mul":
            result_var.set(a * b)
        elif op == "divide":
            result_var.set(a / b)
        else:
            result_var.set("Invalid")
    except:
        result_var.set("Error")

root = tk.Tk()
root.title("Simple Calculator")

tk.Label(root, text="Enter first number:").pack()
entry_a = tk.Entry(root)
entry_a.pack()

tk.Label(root, text="Enter second number:").pack()
entry_b = tk.Entry(root)
entry_b.pack()

tk.Label(root, text="Select operation:").pack()
operator_var = tk.StringVar(value="select")
tk.OptionMenu(root, operator_var, "add", "sub", "mul", "divide").pack()

tk.Button(root, text="Calculate", command=calculate).pack()

result_var = tk.StringVar()
tk.Label(root, text="Result:").pack()
tk.Label(root, textvariable=result_var, font=("Arial", 14)).pack()

root.mainloop()
