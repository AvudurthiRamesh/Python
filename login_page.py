import tkinter as tk
from tkinter import messagebox

#declaring username and pwd as variables
VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"


class LoginPage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Login Page")
        self.geometry("420x360")
        self.resizable(False, False)
        self.configure(bg="#f3f6fb")

        self.show_password = tk.BooleanVar(value=False)

        self._build_ui()

    def _build_ui(self):
        container = tk.Frame(self, bg="white", padx=32, pady=28)
        container.place(relx=0.5, rely=0.5, anchor="center")

        title = tk.Label(
            container,
            text="Welcome Back",
            font=("Segoe UI", 20, "bold"),
            bg="white",
            fg="#1f2937",
        )
        title.pack(pady=(0, 8))

        subtitle = tk.Label(
            container,
            text="Sign in to continue",
            font=("Segoe UI", 10),
            bg="white",
            fg="#6b7280",
        )
        subtitle.pack(pady=(0, 22))

        tk.Label(
            container,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151",
            anchor="w",
        ).pack(fill="x")

        self.username_entry = tk.Entry(
            container,
            font=("Segoe UI", 11),
            width=30,
            relief="solid",
            bd=1,
        )
        self.username_entry.pack(ipady=7, pady=(6, 16))

        tk.Label(
            container,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151",
            anchor="w",
        ).pack(fill="x")

        self.password_entry = tk.Entry(
            container,
            font=("Segoe UI", 11),
            width=30,
            show="*",
            relief="solid",
            bd=1,
        )
        self.password_entry.pack(ipady=7, pady=(6, 10))

        show_password_check = tk.Checkbutton(
            container,
            text="Show password",
            variable=self.show_password,
            command=self._toggle_password,
            bg="white",
            fg="#374151",
            activebackground="white",
            font=("Segoe UI", 9),
        )
        show_password_check.pack(anchor="w", pady=(0, 18))

        login_button = tk.Button(
            container,
            text="Login",
            command=self._login,
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
        )
        login_button.pack(fill="x", ipady=8)

        hint = tk.Label(
            container,
            text="Demo: admin / 1234",
            font=("Segoe UI", 9),
            bg="white",
            fg="#6b7280",
        )
        hint.pack(pady=(16, 0))

        self.username_entry.focus()
        self.bind("<Return>", lambda event: self._login())

    def _toggle_password(self):
        self.password_entry.config(show="" if self.show_password.get() else "*")

    def _login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Missing details", "Please enter username and password.")
            return

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            messagebox.showinfo("Login successful", f"Welcome, {username}!")
            self._open_dashboard(username)
        else:
            messagebox.showerror("Login failed", "Invalid username or password.")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()

    def _open_dashboard(self, username):
        for widget in self.winfo_children():
            widget.destroy()

        self.configure(bg="#eef2ff")

        dashboard = tk.Frame(self, bg="#eef2ff")
        dashboard.pack(expand=True)

        tk.Label(
            dashboard,
            text=f"Hello, {username}!",
            font=("Segoe UI", 22, "bold"),
            bg="#eef2ff",
            fg="#1f2937",
        ).pack(pady=(0, 10))

        tk.Label(
            dashboard,
            text="You are now logged in.",
            font=("Segoe UI", 12),
            bg="#eef2ff",
            fg="#4b5563",
        ).pack(pady=(0, 24))

        tk.Button(
            dashboard,
            text="Logout",
            command=self._logout,
            font=("Segoe UI", 10, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=24,
            pady=8,
        ).pack()

    def _logout(self):
        for widget in self.winfo_children():
            widget.destroy()

        self.configure(bg="#f3f6fb")
        self.show_password.set(False)
        self._build_ui()


if __name__ == "__main__":
    app = LoginPage()
    app.mainloop()
