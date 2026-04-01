import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox


class EmlToPdfGui:

    def __init__(self, root):
        self.root = root
        self.root.title("Batch EML to PDF Converter")
        self.root.geometry("550x300")
        self.root.resizable(False, False)

        # Variables to hold folder paths
        self.input_dir = tk.StringVar()
        self.output_dir = tk.StringVar()

        self.setup_ui()

    def setup_ui(self):
        # Header
        tk.Label(
            self.root,
            text="EML to PDF Batch Converter",
            font=("Arial", 14, "bold"),
        ).pack(pady=(15, 10))

        # Input Directory
        tk.Label(
            self.root, text="Select folder containing .eml files:"
        ).pack(anchor="w", padx=25)
        input_frame = tk.Frame(self.root)
        input_frame.pack(fill="x", padx=20, pady=(2, 10))
        tk.Entry(input_frame, textvariable=self.input_dir, width=50).pack(
            side="left", padx=(0, 5)
        )
        tk.Button(
            input_frame, text="Browse", command=self.browse_input
        ).pack(side="left")

        # Output Directory
        tk.Label(
            self.root, text="Select folder to save PDFs:"
        ).pack(anchor="w", padx=25)
        output_frame = tk.Frame(self.root)
        output_frame.pack(fill="x", padx=20, pady=(2, 15))
        tk.Entry(output_frame, textvariable=self.output_dir, width=50).pack(
            side="left", padx=(0, 5)
        )
        tk.Button(
            output_frame, text="Browse", command=self.browse_output
        ).pack(side="left")

        # Convert Button
        self.convert_btn = tk.Button(
            self.root,
            text="Convert Batch Now",
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=5,
            command=self.convert_files,
        )
        self.convert_btn.pack(pady=10)

        # Status Label
        self.status_label = tk.Label(
            self.root, text="Ready", fg="gray", font=("Arial", 10, "italic")
        )
        self.status_label.pack()

    def browse_input(self):
        folder = filedialog.askdirectory()
        if folder:
            self.input_dir.set(folder)

    def browse_output(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_dir.set(folder)

    def convert_files(self):
        in_dir = self.input_dir.get()
        out_dir = self.output_dir.get()

        # Basic validation
        if not in_dir or not out_dir:
            messagebox.showerror(
                "Error", "Please select both input and output folders."
            )
            return

        self.status_label.config(text="Processing... Please wait.", fg="blue")
        self.root.update()

        try:
            # We call the eml2pdf CLI tool directly using the active uv environment path
            subprocess.run(
                ["eml2pdf", in_dir, out_dir],
                capture_output=True,
                text=True,
                check=True,
            )

            self.status_label.config(text="Conversion Successful!", fg="green")
            messagebox.showinfo(
                "Success", "All .eml files have been successfully converted!"
            )
        except subprocess.CalledProcessError as e:
            self.status_label.config(text="Failed!", fg="red")
            messagebox.showerror(
                "Conversion Error",
                f"An error occurred while running eml2pdf:\n{e.stderr}",
            )
        except Exception as e:
            self.status_label.config(text="Error!", fg="red")
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = EmlToPdfGui(root)
    root.mainloop()