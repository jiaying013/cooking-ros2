#include <functional>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "turtlesim_msgs/msg/pose.hpp"

using std::placeholders::_1;

class PoseLogger : public rclcpp::Node
{
public:                   //called by main
    PoseLogger() : Node("pose_logger")
    {
        sub_ = create_subscription<turtlesim_msgs::msg::Pose>(
            "turtle1/pose", 10, std::bind(&PoseLogger::pose_callback, this, _1)     //pointer to method, object to run on, 
        );
    }

private:
    void pose_callback(const turtlesim_msgs::msg::Pose & msg)
    {
        RCLCPP_INFO_THROTTLE(
            get_logger(), *get_clock(), 1000,
            "x=%.2f y=%.2f theta=%.2f", msg.x, msg.y, msg.theta
        );
    }

    rclcpp::Subscription<turtlesim_msgs::msg::Pose>::SharedPtr sub_;

};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PoseLogger>());
    rclcpp::shutdown();
    return 0;
}