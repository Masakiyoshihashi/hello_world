import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # 配信する頻度を秒数で指定
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1
 # File: hello_publisher.py
def main(args=None):
    rclpy.init(args=args)
    hello_publisher_node = HelloPublisher()
    rclpy.spin(hello_publisher_node)

    hello_publisher_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()



