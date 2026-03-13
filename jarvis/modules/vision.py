import cv2
import mediapipe as mp
import pyautogui
import math
import config
import time

class Vision:
    def __init__(self):
        self.mp_hands = None
        self.mp_draw = None
        self.hands = None
        
        try:
            import mediapipe as mp
            self.mp_hands = mp.solutions.hands
            self.mp_draw = mp.solutions.drawing_utils
            self.hands = self.mp_hands.Hands(
                max_num_hands=1,
                min_detection_confidence=config.HAND_DETECTION_CONFIDENCE,
                min_tracking_confidence=config.HAND_TRACKING_CONFIDENCE
            )
            print("Hand tracking system online.")
        except Exception as e:
            print(f"Hand tracking unavailable: {e}")

        self.cap = cv2.VideoCapture(0)

        self.screen_width, self.screen_height = pyautogui.size()
        self.click_cooldown = 0
        
        # Smooth cursor
        self.prev_x, self.prev_y = 0, 0
        self.prev_x, self.prev_y = 0, 0
        self.smooth_factor = 7 # Increased smoothing
        self.frame_reduction = 100 # Frame reduction for better reachability
        self.last_frame = None

    def get_hand_landmarks(self, frame):
        """Processes frame and returns landmarks if hand is detected."""
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)
        return results

    def run(self):
        """Main vision loop."""
        if not self.cap.isOpened():
            print("Cannot open camera")
            return

        print("Vision system started.")
        while True:
            success, frame = self.cap.read()
            if not success:
                continue

            frame = cv2.flip(frame, 1) # Mirror view for natural interaction
            self.last_frame = frame.copy()
            
            if self.hands:
                results = self.get_hand_landmarks(frame)

                if results.multi_hand_landmarks:
                    for hand_landmarks in results.multi_hand_landmarks:
                        self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                        
                        # Logic for mouse control
                        self.control_mouse(hand_landmarks, frame, results.multi_hand_landmarks)


            cv2.imshow('Jarvis Vision', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()

    def get_snapshot(self):
        """Returns the current frame as an encoded image."""
        if self.last_frame is not None:
            return self.last_frame
        return None

    
    def control_mouse(self, landmarks, frame, all_landmarks):
        """Maps hand gestures to mouse actions."""
        h, w, c = frame.shape
        # Draw frame reduction box
        cv2.rectangle(frame, (self.frame_reduction, self.frame_reduction), (w-self.frame_reduction, h-self.frame_reduction), (255, 0, 255), 2)
        
        # Index Finger Tip (Id 8)
        index_tip = landmarks.landmark[8]
        # Thumb Tip (Id 4)
        thumb_tip = landmarks.landmark[4]

        # Convert to screen coordinates
        # Map range from frame_reduction to w-frame_reduction to 0 to screen_width
        x3 = float(index_tip.x * w)
        y3 = float(index_tip.y * h)
        
        # Clamp to the reduction box
        if x3 < self.frame_reduction: x3 = self.frame_reduction
        if x3 > w - self.frame_reduction: x3 = w - self.frame_reduction
        if y3 < self.frame_reduction: y3 = self.frame_reduction
        if y3 > h - self.frame_reduction: y3 = h - self.frame_reduction

        # Interpolate
        x_interp = float(self.screen_width / (w - 2 * self.frame_reduction) * (x3 - self.frame_reduction))
        y_interp = float(self.screen_height / (h - 2 * self.frame_reduction) * (y3 - self.frame_reduction))

        # Smoothing
        curr_x = self.prev_x + (x_interp - self.prev_x) / self.smooth_factor
        curr_y = self.prev_y + (y_interp - self.prev_y) / self.smooth_factor
        
        # Move mouse (clamped to screen)
        try:
            pyautogui.moveTo(curr_x, curr_y)
            self.prev_x, self.prev_y = curr_x, curr_y
        except pyautogui.FailSafeException:
            pass

        # Click Logic (Distance between thumb and index)
        # Calculate distance in pixel coordinates for consistency
        thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
        index_x, index_y = int(index_tip.x * w), int(index_tip.y * h)
        
        dist = math.hypot(index_x - thumb_x, index_y - thumb_y)
        
        # Visualization of click distance
        cx, cy = (thumb_x + index_x) // 2, (thumb_y + index_y) // 2
        cv2.line(frame, (thumb_x, thumb_y), (index_x, index_y), (255, 0, 0), 2)
        cv2.circle(frame, (cx, cy), 5, (255, 0, 0), cv2.FILLED)

        # Adjusted Threshold for pixel distance (e.g. 30 pixels)
        click_dist_threshold = 30 
        
        if dist < click_dist_threshold:
            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), cv2.FILLED) # Green when clicking
            if time.time() - self.click_cooldown > 0.5: # Debounce
                pyautogui.click()
                self.click_cooldown = time.time()
                print("Click!")

if __name__ == "__main__":
    v = Vision()
    v.run()
