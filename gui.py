import tkinter as tk
from tkinter import ttk, messagebox
from story_essence import add_story, generate_story
import os

class StoryEssenceApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Story Essence Engine")
        self.geometry("800x600")

        # Create a notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(pady=10, padx=10, fill="both", expand=True)

        # Create frames for each tab
        self.add_story_tab = ttk.Frame(self.notebook)
        self.generate_story_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.add_story_tab, text="Add Story")
        self.notebook.add(self.generate_story_tab, text="Generate Story")

        # Set up the content for each tab
        self.setup_add_story_tab()
        self.setup_generate_story_tab()

    def setup_add_story_tab(self):
        # --- Category Selection ---
        controls_frame = ttk.Frame(self.add_story_tab)
        controls_frame.pack(side="top", fill="x", padx=10, pady=10)

        ttk.Label(controls_frame, text="Select Story Category:").pack(side="left", padx=(0, 10))
        self.category_var = tk.StringVar()
        self.category_selector = ttk.Combobox(
            controls_frame,
            textvariable=self.category_var,
            values=["Free Text Story", "Founder Story (Survey)"],
            state="readonly"
        )
        self.category_selector.pack(side="left")
        self.category_selector.bind("<<ComboboxSelected>>", self.on_category_select)

        # --- Input Frames ---
        self.input_frames_container = ttk.Frame(self.add_story_tab)
        self.input_frames_container.pack(side="top", fill="both", expand=True, padx=10, pady=5)

        self.free_text_frame = ttk.Frame(self.input_frames_container)
        self.founder_story_frame = ttk.Frame(self.input_frames_container)

        # --- Free Text Widgets ---
        ttk.Label(self.free_text_frame, text="Enter your story below:").pack(anchor="w", pady=(0, 5))
        self.free_text_widget = tk.Text(self.free_text_frame, wrap="word", height=20)
        self.free_text_widget.pack(fill="both", expand=True)

        # --- Founder Story Survey Widgets ---
        self.survey_entries = {}
        survey_questions = [
            "Founder's Name:",
            "The 'Aha!' Moment (when the idea was born):",
            "The Biggest Challenge Faced:",
            "Core Mission/Vision:"
        ]
        for question in survey_questions:
            frame = ttk.Frame(self.founder_story_frame)
            frame.pack(fill='x', pady=5)
            lbl = ttk.Label(frame, text=question, width=40)
            lbl.pack(side='left', padx=5)
            entry = ttk.Entry(frame)
            entry.pack(side='left', fill='x', expand=True, padx=5)
            self.survey_entries[question] = entry

        # --- Save Button ---
        self.save_button = ttk.Button(self.add_story_tab, text="Save Story", command=self.save_story)
        self.save_button.pack(side="bottom", pady=10)

        # Set initial state
        self.category_selector.current(0)
        self.on_category_select(None)

    def on_category_select(self, event):
        # Hide all frames first
        self.free_text_frame.pack_forget()
        self.founder_story_frame.pack_forget()

        # Show the selected frame
        selected_category = self.category_var.get()
        if selected_category == "Free Text Story":
            self.free_text_frame.pack(fill="both", expand=True)
        elif selected_category == "Founder Story (Survey)":
            self.founder_story_frame.pack(fill="both", expand=True)

    def save_story(self):
        category = self.category_var.get()
        text_to_save = ""

        if not category:
            messagebox.showwarning("Warning", "Please select a category first.")
            return

        if category == "Free Text Story":
            text_to_save = self.free_text_widget.get("1.0", tk.END).strip()
            if not text_to_save:
                messagebox.showwarning("Warning", "The story text cannot be empty.")
                return
            # Clear the widget
            self.free_text_widget.delete("1.0", tk.END)

        elif category == "Founder Story (Survey)":
            story_parts = []
            all_fields_empty = True
            for question, entry in self.survey_entries.items():
                answer = entry.get().strip()
                if answer:
                    all_fields_empty = False
                    story_parts.append(f"{question} {answer}")
                # Clear the entry
                entry.delete(0, tk.END)

            if all_fields_empty:
                messagebox.showwarning("Warning", "Please fill out at least one field in the survey.")
                return
            text_to_save = "\n".join(story_parts)

        # Call the backend function to save the story
        try:
            add_story(text_to_save, category)
            messagebox.showinfo("Success", "Story has been saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save story: {e}")

    def setup_generate_story_tab(self):
        # --- Input Controls ---
        controls_frame = ttk.Frame(self.generate_story_tab)
        controls_frame.pack(side="top", fill="x", padx=10, pady=10)

        ttk.Label(controls_frame, text="Prompt:").pack(side="left", padx=(0, 5))
        self.prompt_entry = ttk.Entry(controls_frame)
        self.prompt_entry.pack(side="left", fill="x", expand=True, padx=(0, 20))

        ttk.Label(controls_frame, text="Platform:").pack(side="left", padx=(0, 5))
        self.platform_var = tk.StringVar()
        self.platform_selector = ttk.Combobox(
            controls_frame,
            textvariable=self.platform_var,
            values=["Twitter", "LinkedIn", "Facebook", "Instagram Post", "LinkedIn Article"],
            state="readonly"
        )
        self.platform_selector.pack(side="left")
        self.platform_selector.current(0)

        # --- Generate Button ---
        self.generate_button = ttk.Button(self.generate_story_tab, text="Generate Story", command=self.generate_and_display_story)
        self.generate_button.pack(side="top", pady=5)

        # --- Output Area ---
        output_frame = ttk.Frame(self.generate_story_tab)
        output_frame.pack(side="bottom", fill="both", expand=True, padx=10, pady=(5, 10))

        ttk.Label(output_frame, text="Generated Story:").pack(anchor="w")
        self.generated_text = tk.Text(output_frame, wrap="word", height=15, state="disabled")
        self.generated_text.pack(fill="both", expand=True, pady=(5, 0))

        # Add a scrollbar
        scrollbar = ttk.Scrollbar(self.generated_text, command=self.generated_text.yview)
        self.generated_text.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def generate_and_display_story(self):
        prompt = self.prompt_entry.get().strip()
        platform = self.platform_var.get()

        if not prompt:
            messagebox.showwarning("Warning", "Please enter a prompt.")
            return

        if not os.getenv("GOOGLE_API_KEY"):
            messagebox.showerror("Error", "GOOGLE_API_KEY environment variable is not set.")
            return

        # Disable button and show loading message
        self.generate_button.config(state="disabled")
        self.generated_text.config(state="normal")
        self.generated_text.delete("1.0", tk.END)
        self.generated_text.insert("1.0", "Generating... Please wait.")
        self.update_idletasks() # Force UI update

        try:
            # Call the backend function
            new_story = generate_story(prompt, platform)

            # Display the result
            self.generated_text.delete("1.0", tk.END)
            self.generated_text.insert("1.0", new_story)

        except Exception as e:
            self.generated_text.delete("1.0", tk.END)
            self.generated_text.insert("1.0", f"An error occurred:\n{e}")
        finally:
            # Re-enable button and set text area to read-only
            self.generate_button.config(state="normal")
            self.generated_text.config(state="disabled")


if __name__ == "__main__":
    app = StoryEssenceApp()
    app.mainloop()
