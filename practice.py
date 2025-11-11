import customtkinter as ctk

def on_button_click(var_to_set):
    """Callback function for the button click."""
    var_to_set.set(True)  # Set the variable when the button is clicked

def main():
    app = ctk.CTk()
    app.title("Wait for Button Click")
    app.geometry("300x200")

    # Create a BooleanVar to signal the button click
    button_clicked_var = ctk.BooleanVar(value=False)

    label = ctk.CTkLabel(app, text="Click the button to continue...")
    label.pack(pady=20)

    button = ctk.CTkButton(app, text="Continue", command=lambda: on_button_click(button_clicked_var))
    button.pack(pady=10)

    print("Program waiting for button click...")

    # Wait until button_clicked_var is set to True
    app.wait_variable(button_clicked_var)

    print("Button clicked! Program continues...")

    # You can now perform actions that depend on the button being clicked
    label.configure(text="Button was clicked! Program finished.")
    
    app.mainloop()

main()