import rclpy
from rclpy.node import Node
from interface.srv import FaceDetector
from ament_index_python.packages import get_package_share_directory
from cv_bridge import CvBridge
import cv2
import face_recognition
import time
from rich.logging import RichHandler
import logging

class FaceDetectServer(Node):

    def __init__(self):
        super().__init__('face_detect_server')
        logging.basicConfig(level=logging.INFO, datefmt="[%X]", handlers=[RichHandler(rich_tracebacks=True)])
        self.logger = logging.getLogger(__name__)
        self.bridge = CvBridge()
        self.service = self.create_service(FaceDetector, '/face_detect', self.detect_face_callback)
        self.default_image_path = get_package_share_directory('face_detect_service') + '/resource/default.png'
        self.logger.info(f"get image at {self.default_image_path}")
        

    def detect_face_callback(self, request, response):
        # 为什么request里有数据，但是.srv文件里不定义request？
        if request.image.data:
            cv_image = self.bridge.imgmsg_to_cv2(request.image, desired_encoding='bgr8')
            self.get_logger().info("Image received from request.")
        else:
            cv_image = cv2.imread(self.default_image_path)
            self.get_logger().info("No image in request; using default image.")

        start_time = time.time()
        self.get_logger().info("Starting face detection...")
        face_locations = face_recognition.face_locations(cv_image)
        end_time = time.time()
        detection_time = end_time - start_time
        self.get_logger().info(f"Face detection completed in {detection_time:.4f} seconds.")
        self.get_logger().info(f"Detected {len(face_locations)} face(s). Locations: {face_locations}")

        # make response
        response.number = len(face_locations)
        for (top, right, bottom, left) in face_locations:
            response.top.append(top)
            response.right.append(right)
            response.bottom.append(bottom)
            response.left.append(left)
        return response
    
def main(args=None):
    rclpy.init(args=args)
    node = FaceDetectServer()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()
