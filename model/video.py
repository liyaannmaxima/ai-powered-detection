import cv2
import os

def extract_frame(video_path):
    """
    Extracts the middle frame from a video and saves it as a temporary image.
    Returns the path to the extracted frame image.
    """
    try:
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"Error: Could not open video {video_path}")
            return None

        # Get total number of frames
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total_frames <= 0:
            print(f"Error: Video {video_path} has no frames.")
            cap.release()
            return None

        # Calculate the middle frame index
        middle_frame_index = total_frames // 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, middle_frame_index)

        ret, frame = cap.read()
        if not ret:
            print(f"Error: Could not read frame at index {middle_frame_index}")
            cap.release()
            return None

        # Save the frame as a temporary image
        frame_path = video_path + ".frame.jpg"
        cv2.imwrite(frame_path, frame)

        cap.release()
        return frame_path
    except Exception as e:
        print(f"Error in extract_frame: {e}")
        return None
