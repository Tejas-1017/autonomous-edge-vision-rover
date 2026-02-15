import gradio as gr
def steer_rover(obstacle_distance_m, vision_heading):
    action = "STEER RIGHT 35°" if obstacle_distance_m < 1.2 else "DRIVE FORWARD (1.5 m/s)"
    return action, f"{obstacle_distance_m:.1f} m", "CLEAR PATH" if obstacle_distance_m >= 1.2 else "OBSTACLE DETECTED"
demo = gr.Interface(
    fn=steer_rover,
    inputs=[gr.Slider(0.2, 5.0, value=2.5, label="Obstacle Distance (meters)"), gr.Slider(-90, 90, value=0, label="Vision Heading (degrees)")],
    outputs=[gr.Textbox(label="Autonomous Navigation Command"), gr.Textbox(label="LIDAR / Vision Depth"), gr.Textbox(label="Path State")],
    title="🚜 Autonomous Edge Vision Rover (ROS2 + YOLOv11)"
)
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7878, share=False)
