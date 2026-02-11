import rclpy
from rclpy.node import Node
from interface.srv import FaceDetector
from cv_bridge import CvBridge
from sensor_msgs.msg import Image
import cv2
from rich.logging import RichHandler
import logging
from ament_index_python.packages import get_package_share_directory

class FaceDetectClient(Node):
    def __init__(self):
        super().__init__('face_detect_client')
        logging.basicConfig(level=logging.INFO, datefmt="[%X]", handlers=[RichHandler(rich_tracebacks=True)])
        self.logger = logging.getLogger(__name__)
        self.logger.info("FaceDetectClient initialized.")
        self.bridge = CvBridge()
        self.client = self.create_client(FaceDetector, '/face_detect')
        self.test_image_path = get_package_share_directory('face_detect_service') + '/resource/test.png'
        self.image = cv2.imread(self.test_image_path)

    def send_request(self):
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        request = FaceDetector.Request()
        request.image = self.bridge.cv2_to_imgmsg(self.image, encoding='bgr8')
        self.logger.info("Sending image to face detection service...")
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is not None:
            self.logger.info("Received response from face detection service.")
            self.show_face_locations(future.result())       
        else:
            self.logger.error("Service call failed %r" % (future.exception(),))
    
    def show_face_locations(self, response):
        for i in range(response.number):
            top = response.top[i]
            right = response.right[i]
            bottom = response.bottom[i]
            left = response.left[i]
            cv2.rectangle(self.image, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.imshow("Detected Faces", self.image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

def main(args=None):
    rclpy.init(args=args)
    face_detect_client = FaceDetectClient()
    face_detect_client.send_request()
    rclpy.shutdown()

if __name__ == '__main__':
    main()