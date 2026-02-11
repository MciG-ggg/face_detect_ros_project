import face_recognition
import cv2
import ament_index_python
from rich.logging import RichHandler
import logging

def main():
    logging.basicConfig(level=logging.INFO, datefmt="[%X]", handlers=[RichHandler(rich_tracebacks=True)])
    logger = logging.getLogger(__name__)

    default_image_path = ament_index_python.get_package_share_directory('face_detect_service') + '/resource/default.png'
    logger.info(f"Loading image from: {default_image_path}")

    image = cv2.imread(default_image_path)
    if image is None:
        logger.error(f"Failed to load image from path: {default_image_path}")
        return

    face_locations = face_recognition.face_locations(image)
    logger.info(f"Found {len(face_locations)} face(s) in the image.")
    logger.info(f"Face locations: {face_locations}")    

    for (top, right, bottom, left) in face_locations:
        cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)

    logger.info("Displaying image with detected faces. Press any key to exit.")
    cv2.imshow("Face Detection", image)
    # cv2.imwrite("detected_faces.png", image)
    # logger.info("Image with detected faces saved as 'detected_faces.png'.")
    cv2.waitKey(0)


if __name__ == "__main__":
    main()