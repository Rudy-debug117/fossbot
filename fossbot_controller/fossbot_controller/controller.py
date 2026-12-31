import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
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

        self.canvas.bind("<ButtonPress-1>", self.on_click)
        self.canvas.bind("<ButtonRelease-1>", self.stop)
        self.canvas.bind("<Leave>", self.stop)
        self.window.bind("<space>", self.stop)

        self.speed = 0.0

        self.node = Node("fossbot_controller")
        self.publisher = self.node.create_publisher(
            Twist, "/cmd_vel", 10
        )

        self.window.protocol("WM_DELETE_WINDOW", self.close)
        self.window.bind("<FocusOut>", self.stop)
        self.publish_velocity()

    def on_click(self, event):
        if event.y < 180:
            self.speed = 0.2
            self.status.config(text="Status: FORWARD", fg="#4ADE80")
        elif event.y > 180:
            self.speed = -0.2
            self.status.config(text="Status: BACKWARD", fg="#FF5263")
        else:
            self.stop()

    def stop(self, event=None):
        self.speed = 0.0
        self.status.config(text="Status: STOPPED", fg="white")

    def publish_velocity(self):
        msg = Twist()
        msg.linear.x = self.speed
        self.publisher.publish(msg)
        rclpy.spin_once(self.node, timeout_sec=0.0)
        self.window.after(100, self.publish_velocity)

    def close(self):
        self.stop()
        self.publisher.publish(Twist())
        self.window.destroy()

    def run(self):
        self.window.mainloop()


def main():
    rclpy.init()
    controller = RobotController()

    try:
        controller.run()
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            controller.publisher.publish(Twist())
        controller.node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
