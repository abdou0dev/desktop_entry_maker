from tkinter import *
import os, shutil
from tkinter import messagebox


def submit():
    path = entry.get()
    # Determine app name
    name = os.path.basename(path)
    if os.path.exists(path):
        # Generating Text file
        text = f'''[Desktop Entry]
Version=1.0
Type=Application
Name={name}
Comment=Launch {name}
Exec="{path}"
Icon=/path/to/your/icon.png
Terminal=false
Categories=Utility;'''

        # Creating desktop entry file.
        with open(os.path.expanduser(f"~/.local/share/applications/{name}.desktop"), 'w') as f:
            f.write(text)
        # Copying file to desktop.
        shutil.copy(os.path.expanduser(f"~/.local/share/applications/{name}.desktop"), os.path.expanduser("~/Desktop"))
        os.chmod(os.path.expanduser(f"~/Desktop/{name}.desktop"), 0o755)
        status.config(text="Done.")
    # Handling none existing path.
    else:
        messagebox.showerror("Error", "Path does not exist")

window = Tk() # Instantiate an instance of a window.
window.title("Desktop Entry Maker")

# Entry
label = Label(window,
              text="Enter the path of your application",
              font=("Arial", 15))
entry = Entry(window,
              font=("Arial", 15),)

# Button
submit_button = Button(window,
                       text="Submit",
                       font=("Arial", 10),
                       command=submit)

# Status
status = Label(window,
               text="",
               font=("Arial", 15), )

# Packing
label.pack()
entry.pack()
submit_button.pack(side=RIGHT)
status.pack()
window.mainloop()