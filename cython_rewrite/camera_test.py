import cv2
import numpy as np
import time # Optional: For FPS calculation

class ColorRegion:
    """
    Represents a quadrilateral region on a specific camera feed
    for mean color calculation and display.
    """
    def __init__(self, points, camera_index):
        """
        Initializes the ColorRegion.

        Args:
            points (list or tuple): A list/tuple of 4 (x, y) coordinates
                                     defining the quadrilateral corners.
                                     Order matters for drawing.
            camera_index (int): The index of the camera this region belongs to (e.g., 0 or 1).
        """
        if len(points) != 4:
            raise ValueError("ColorRegion requires exactly 4 points.")

        self.points = np.array(points, dtype=np.int32)
        # Reshape for OpenCV drawing functions (needs shape: (num_points, 1, 2))
        self.np_points = self.points.reshape((-1, 1, 2))
        self.camera_index = camera_index
        self.mean_color_bgr = (0, 0, 0) # Default color

    def calculate_mean_color(self, frame):
        """
        Calculates the mean BGR color of the pixels inside the quadrilateral region.

        Args:
            frame (numpy.ndarray): The camera frame on which to calculate the color.

        Returns:
            tuple: The mean color as a (B, G, R) tuple, or (0, 0, 0) if calculation fails.
        """
        # 1. Create a mask of the same size as the frame, initialized to black (0)
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)

        # 2. Draw the filled quadrilateral onto the mask with white color (255)
        cv2.fillPoly(mask, [self.np_points], 255)

        # 3. Calculate the mean color within the masked region
        # cv2.mean returns (mean_B, mean_G, mean_R, mean_Alpha)
        # We only care about BGR.
        mean_val = cv2.mean(frame, mask=mask)

        # Check if the mask actually contained any pixels (avoid division by zero internally in cv2.mean)
        if np.sum(mask) > 0:
             # Convert float means to integers for color representation
            self.mean_color_bgr = tuple(map(int, mean_val[:3]))
        else:
            # If the region is somehow empty or outside the frame, default to black
             self.mean_color_bgr = (0, 0, 0)

        return self.mean_color_bgr

    def draw(self, frame, outline_color=(255, 255, 255), outline_thickness=1):
        """
        Draws the quadrilateral region onto the frame, filled with its mean color,
        and optionally draws an outline. Recalculates mean color first.

        Args:
            frame (numpy.ndarray): The frame to draw on.
            outline_color (tuple): BGR color for the outline.
            outline_thickness (int): Thickness of the outline.
        """
        # 1. Calculate the mean color based on the *current* frame content
        self.calculate_mean_color(frame)

        # 2. Draw the filled quadrilateral with the calculated mean color
        cv2.fillPoly(frame, [self.np_points], self.mean_color_bgr)

        # 3. Draw the outline (optional, but good for visibility)
        if outline_thickness > 0:
            cv2.polylines(frame, [self.np_points], isClosed=True, color=outline_color, thickness=outline_thickness)

# --- Main Program ---

def main():
    # --- Configuration ---
    CAM_INDEX_1 = 0  # Try 0 for built-in, 1+ for external USB cams
    CAM_INDEX_2 = 1  # Adjust if needed

    # Define quadrilateral points for each camera
    # Format: [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]
    # Ensure points are within the expected camera resolution (e.g., 640x480)
    # Make sure points are in clockwise or counter-clockwise order.
    points_cam1 = [(100, 100), (250, 110), (240, 280), (110, 270)]
    points_cam2 = [(50, 150), (180, 150), (200, 350), (70, 380)]

    # --- Initialization ---
    print("Attempting to open cameras...")
    cap1 = cv2.VideoCapture(CAM_INDEX_1)
    cap2 = cv2.VideoCapture(CAM_INDEX_2)

    if not cap1.isOpened():
        print(f"Error: Could not open camera {CAM_INDEX_1}.")
        return
    if not cap2.isOpened():
        print(f"Error: Could not open camera {CAM_INDEX_2}.")
        cap1.release() # Release the first one if the second failed
        return

    print("Cameras opened successfully.")

    # Set desired resolution (optional, might not be supported by all cameras)
    # cap1.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    # cap1.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    # cap2.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    # cap2.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    # Get actual resolution after attempting to set it
    width1 = int(cap1.get(cv2.CAP_PROP_FRAME_WIDTH))
    height1 = int(cap1.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width2 = int(cap2.get(cv2.CAP_PROP_FRAME_WIDTH))
    height2 = int(cap2.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Cam {CAM_INDEX_1} resolution: {width1}x{height1}")
    print(f"Cam {CAM_INDEX_2} resolution: {width2}x{height2}")

    # Create ColorRegion instances
    # Adjust points if they go outside the actual camera resolution
    # (Basic clamping example, more sophisticated checks might be needed)
    points_cam1_adj = [(max(0, min(p[0], width1-1)), max(0, min(p[1], height1-1))) for p in points_cam1]
    points_cam2_adj = [(max(0, min(p[0], width2-1)), max(0, min(p[1], height2-1))) for p in points_cam2]

    region1 = ColorRegion(points_cam1_adj, CAM_INDEX_1)
    region2 = ColorRegion(points_cam2_adj, CAM_INDEX_2)

    window_name1 = f"Webcam {CAM_INDEX_1}"
    window_name2 = f"Webcam {CAM_INDEX_2}"

    prev_time = time.time() # For FPS calculation

    # --- Main Loop ---
    while True:
        # Read frames
        ret1, frame1 = cap1.read()
        ret2, frame2 = cap2.read()

        # Check if frames were read successfully
        if not ret1:
            print(f"Error: Failed to grab frame from camera {CAM_INDEX_1}")
            # Optionally display a blank/error frame
            frame1 = np.zeros((height1, width1, 3), dtype=np.uint8)
            cv2.putText(frame1, "CAM ERROR", (50, height1 // 2), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            # break # Or break if you want to stop on error

        if not ret2:
            print(f"Error: Failed to grab frame from camera {CAM_INDEX_2}")
            frame2 = np.zeros((height2, width2, 3), dtype=np.uint8)
            cv2.putText(frame2, "CAM ERROR", (50, height2 // 2), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            # break # Or break if you want to stop on error

        # Process frames: Draw the regions
        if ret1: # Only process if frame is valid
            region1.draw(frame1)
            # Display mean color text (optional)
            mean_col_txt1 = f"Mean: {region1.mean_color_bgr}"
            cv2.putText(frame1, mean_col_txt1, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)


        if ret2: # Only process if frame is valid
            region2.draw(frame2)
             # Display mean color text (optional)
            mean_col_txt2 = f"Mean: {region2.mean_color_bgr}"
            cv2.putText(frame2, mean_col_txt2, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)

        # --- Calculate and Display FPS (Optional) ---
        current_time = time.time()
        fps = 1.0 / (current_time - prev_time)
        prev_time = current_time
        fps_text = f"FPS: {fps:.1f}"
        if ret1: cv2.putText(frame1, fps_text, (width1 - 100, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        if ret2: cv2.putText(frame2, fps_text, (width2 - 100, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        # --- End FPS ---


        # Display frames
        cv2.imshow(window_name1, frame1)
        cv2.imshow(window_name2, frame2)

        # Check for 'q' key press to exit
        key = cv2.waitKey(1) & 0xFF # Wait 1ms
        if key == ord('q'):
            print("Exiting...")
            break

    # --- Cleanup ---
    cap1.release()
    cap2.release()
    cv2.destroyAllWindows()
    print("Resources released.")

if __name__ == "__main__":
    main()