import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MARGIN = 10
FONT_SIZE = 1
FONT_THICKNESS = 1
HANDEDNESS_TEXT_COLOR = (88, 205, 54)  #cor da linha (verde)

def draw_landmarks_on_image(image, detection_result):
    annotated_image = image.copy()
    height, width, _ = annotated_image.shape
    
    hand_landmarks_list = detection_result.hand_landmarks
    handedness_list = detection_result.handedness
    
    
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),          #- Polegar
        (0, 5), (5, 6), (6, 7), (7, 8),          #- Indicador
        (0, 9), (9, 10), (10, 11), (11, 12),     #- Médio
        (0, 13), (13, 14), (14, 15), (15, 16),   #- Anelar
        (0, 17), (17, 18), (18, 19), (19, 20),   #- Mínimo
    ]
    
    for idx in range(len(hand_landmarks_list)):
        hand_landmarks = hand_landmarks_list[idx]
        handedness = handedness_list[idx]
        
        
        for landmark in hand_landmarks:
            x = int(landmark.x * width)
            y = int(landmark.y * height)
            cv2.circle(annotated_image, (x, y), 5, (0, 255, 0), -1)
        
        
        for connection in HAND_CONNECTIONS:
            start_idx, end_idx = connection
            start_landmark = hand_landmarks[start_idx]
            end_landmark = hand_landmarks[end_idx]
            
            start_x = int(start_landmark.x * width)
            start_y = int(start_landmark.y * height)
            end_x = int(end_landmark.x * width)
            end_y = int(end_landmark.y * height)
            
            cv2.line(annotated_image, (start_x, start_y), (end_x, end_y), (255, 0, 0), 2)
        
        
        x_coords = [landmark.x for landmark in hand_landmarks]
        y_coords = [landmark.y for landmark in hand_landmarks]
        text_x = int(min(x_coords) * width)
        text_y = int(min(y_coords) * height) - MARGIN
        
        cv2.putText(
            annotated_image,
            f"{handedness[0].category_name} ({handedness[0].score:.2f})",
            (text_x, text_y),
            cv2.FONT_HERSHEY_DUPLEX,
            FONT_SIZE,
            HANDEDNESS_TEXT_COLOR,
            FONT_THICKNESS,
            cv2.LINE_AA
        )
    
    return annotated_image

def main():
    
    model_path = 'hand_landmarker.task'    
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=2,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5
    )
    detector = vision.HandLandmarker.create_from_options(options)

    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Erro: Não foi possível abrir a webcam")
        return


    while cap.isOpened():
        _, frame = cap.read()
       
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        # mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame) # teste de cores
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        detection_result = detector.detect(mp_image)
        annotated_image = draw_landmarks_on_image(rgb_frame, detection_result)        
        annotated_image_bgr = cv2.cvtColor(annotated_image, cv2.COLOR_RGB2BGR)
        
        cv2.imshow('Hand Tracking - MediaPipe Tasks API', annotated_image_bgr)
        # cv2.imshow('Hand Tracking - MediaPipe Tasks API', annotated_image) teste de cores

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()