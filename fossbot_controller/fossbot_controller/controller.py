import tkinter as tk


class RobotController:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("FossBot Controller")
        self.window.geometry("600x500")
        self.window.configure(bg="#121212")
        self.window.resizable(False, False)

        self.title = tk.Label(
            self.window,
            text="FOSSBOT CONTROLLER",
            font=("Arial", 20, "bold"),
            bg="#121212",
            fg="white"
        )
        self.title.pack(pady=15)

        self.canvas = tk.Canvas(
            self.window,
            width=560,
            height=360,
            bg="#202020",
            highlightthickness=0
        )
        self.canvas.pack()

        self.canvas.create_rectangle(
            0, 0, 560, 180,
            fill="#16382A",
            outline=""
        )

        self.canvas.create_rectangle(
            0, 180, 560, 360,
            fill="#401C24",
            outline=""
        )

        self.canvas.create_line(
            0, 180, 560, 180,
            fill="white", width=2
        )

        self.canvas.create_text(
            280, 90,
            text="FORWARD",
            fill="#4ADE80",
            font=("Arial", 24, "bold")
        )

        self.canvas.create_text(
            280, 270,
            text="BACKWARD",
            fill="#FF5263",
            font=("Arial", 24, "bold")
        )

        self.status = tk.Label(
            self.window,
            text="Status: STOPPED",
            font=("Arial", 14),
            bg="#121212",
            fg="white"
        )
        self.status.pack(pady=15)

    def run(self):
        self.window.mainloop()


def main():
    controller = RobotController()
    controller.run()


if __name__ == "__main__":
    main()
