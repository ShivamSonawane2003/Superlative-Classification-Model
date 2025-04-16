import cv2
import os
import time

def capture_images(folder_name, num_images):
    # Create the "Objects" directory if it doesn't exist
    objects_folder = os.path.join(os.getcwd(), "Objects")
    if not os.path.exists(objects_folder):
        os.makedirs(objects_folder)

    # Create the specified folder within the "Objects" directory
    folder_path = os.path.join(objects_folder, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    # Initialize the camera
    cap = cv2.VideoCapture(0)

    # Counter for captured images
    count = 0

    # Display countdown timer on the frame
    for i in range(20, 0, -1):
        ret, frame = cap.read()
        frame_text = f"Capturing will start in: {i}"
        cv2.putText(frame, frame_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow('Frame', frame)
        cv2.waitKey(1000)

    print("Capturing started...")

    while count < num_images:
        ret, frame = cap.read()
        
        # Resize the frame to 224x224
        frame_resized = cv2.resize(frame, (224, 224))

        # Display the frame
        cv2.imshow('Frame', frame_resized)

        # Save the resized frame to the specified folder
        image_name = os.path.join(folder_path, f"image_{count}.jpg")
        cv2.imwrite(image_name, frame_resized)

        count += 1

        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the camera and close all OpenCV windows
    cap.release()
    cv2.destroyAllWindows()

# Input from the user
folder_name = input("Enter the folder name to store images: ")
num_images = 200

# Call the function to capture images
capture_images(folder_name, num_images)
