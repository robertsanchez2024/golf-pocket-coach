import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils


def extract_setup_frame(video_path: str, output_path: str = "setup_frame.png"):
    print("OpenCV version:", cv2.__version__)
    capture = cv2.VideoCapture(video_path)

    try:
        if not capture.isOpened():
            print(f"Could not open video file: {video_path}")
            return False
        
        ret, frame = capture.read()
        if not ret:
            print("Error reading first frame from video.")
            return False

        cv2.imwrite(output_path, frame)
        print(f"Saved first frame as {output_path}")
        return True

    except Exception as e:
        print("Unexpected error:", e)
        return False
    
    finally:
        capture.release()


def skeleton_outline_onframe(image_path: str, output_path: str = "pose_output.png"):
    image = cv2.imread(image_path)
    if image is None:
        print(f"Could not load image: {image_path}")
        return False

    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    with mp_pose.Pose(static_image_mode=True) as pose:
        results = pose.process(image_rgb)

        if not results.pose_landmarks:
            print("No pose detected.")
            return False

        print("Pose detected! Drawing skeleton outline now!")

        output = image.copy()
        mp_drawing.draw_landmarks(
            output,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        cv2.imwrite(output_path, output)
        print(f"Skeleton outline saved as {output_path}")

        return True


if __name__=="__main__":
    video_ok = extract_setup_frame("swing.mp4")
    if video_ok:
        skeleton_outline_onframe("setup_frame.png")