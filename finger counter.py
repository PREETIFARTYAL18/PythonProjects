import cv2
import mediapipe as mp

# Initialize MediaPipe Hand Module
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# Open Webcam
cap = cv2.VideoCapture(0)

# Define Hand Tracking Model
with mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5, max_num_hands=2) as hands:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Flip frame for mirror view
        frame = cv2.flip(frame, 1)

        # Convert to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame
        results = hands.process(frame_rgb)

        total_fingers = 0  # To count fingers from both hands

        if results.multi_hand_landmarks and results.multi_handedness:
            for hand_label, hand_landmarks in zip(results.multi_handedness, results.multi_hand_landmarks):
                label = hand_label.classification[0].label  # "Left" or "Right"
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Get landmark positions
                landmarks = hand_landmarks.landmark
                h, w, _ = frame.shape

                # Annotate landmark numbers
                for i, lm in enumerate(landmarks):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    cv2.circle(frame, (cx, cy), 5, (255, 0, 0), -1)
                    cv2.putText(frame, str(i), (cx, cy), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 255), 1)

                # Define finger tips
                finger_tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky
                thumb_tip = 4
                finger_names = ['Thumb', 'Index', 'Middle', 'Ring', 'Pinky']

                fingers = []

                # Thumb condition (left and right hand differ)
                if label == "Right":
                    if landmarks[thumb_tip].x < landmarks[3].x:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                else:
                    if landmarks[thumb_tip].x > landmarks[3].x:
                        fingers.append(1)
                    else:
                        fingers.append(0)

                # Other four fingers
                for tip in finger_tips:
                    if landmarks[tip].y < landmarks[tip - 2].y:
                        fingers.append(1)
                    else:
                        fingers.append(0)

                raised = [finger_names[i] for i in range(5) if fingers[i] == 1]

                total_fingers += fingers.count(1)

                # Show hand label and raised fingers
                cv2.putText(frame, f'{label} Hand: {" ".join(raised)}',
                            (10, 50 if label == "Right" else 90), cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (255, 255, 0), 2)

        # Display the total count
        cv2.putText(frame, f'Total Fingers: {total_fingers}', (10, 450),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Show the frame
        cv2.imshow("Enhanced Finger Counter", frame)

        # Break the loop on 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release and Close
cap.release()
cv2.destroyAllWindows()
