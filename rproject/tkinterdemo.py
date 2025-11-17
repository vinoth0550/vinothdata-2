import tkinter as tk

root = tk.Tk()  # Create the main window
tk.Button(root, text="Click Me!", command=lambda: print("Hello!")).pack()
root.mainloop()  # Keep the window open
