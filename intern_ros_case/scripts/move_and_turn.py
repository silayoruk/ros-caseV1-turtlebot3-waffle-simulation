#!/usr/bin/env python3
import math
import rospy
from geometry_msgs.msg import Twist

#twist cbmd_vel e gonderilecek mesaj tipi

#belirli  bir hız komutunu (twist) belirli bir sure boyunca (s) duzenli araliklarla (hz) cmd_vel e yayinla
#5 saniye boyunca saniyede 10 kez toplam yaklasik 50 adet twist mesaji yayınlayacak
def publish_for_duration(pub, twist, duration_s, rate_hz=10):
    rate = rospy.Rate(rate_hz)
    start = rospy.Time.now()
    while not rospy.is_shutdown() and (rospy.Time.now() - start).to_sec() < duration_s:
        pub.publish(twist)
        rate.sleep()

def stop(pub, duration_s=1.0):
    pub.publish(Twist()) #bos varsayilan mesaj
    publish_for_duration(pub, Twist(), duration_s)

def main():
    rospy.init_node("intern_ros_case_move_and_turn")
    pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
    
    #publisher baglantisi icin bekleme
    rospy.sleep(1.0)

    #robot 20m/s hiz ile 5 saniye boyunca ileri gitsin
    forward = Twist()
    forward.linear.x = 0.20
    publish_for_duration(pub, forward, 5.0)

    #robot dursun
    stop(pub, 1.0)

    #90 derece don t=(n/2)*w
    turn = Twist()
    turn.angular.z = 0.20 #rad/s
    turn_time = (math.pi / 2.0) / abs(turn.angular.z)
    publish_for_duration(pub, turn, turn_time)

    #robot dursun
    stop(pub, 1.0)

    rospy.loginfo("Robot 5 saniye ileri hareket etti ve 90 derece döndü.")

#ana program olarak calistiriliyorsa maini baslat
if __name__ == "__main__":
    main()