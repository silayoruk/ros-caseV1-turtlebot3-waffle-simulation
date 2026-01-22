#!/usr/bin/env python3
import rospy
import math
from geometry_msgs.msg import Twist, Point
from nav_msgs.msg import Odometry
from tf.transformations import euler_from_quaternion

class RobotController:
    def __init__(self):

        #nodeu baslat
        rospy.init_node("robot_controller")

        #robotun anlik pozisyonlari
        self.current_x = 0.0
        self.current_y = 0.0
        self.current_yaw = 0.0

        #cmd_vel yayincisi
        self.cmd_vel_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)

        #subscribe olma
        self.odom_sub = rospy.Subscriber("/odom", Odometry, self.odom_callback)

        rospy.sleep(1.0)

    def odom_callback(self, msg):

        #konum verisi al
        self.current_x = msg.pose.pose.position.x
        self.current_y = msg.pose.pose.position.y

        #aci verisi al
        orientation_q = msg.pose.pose.orientation
        orientation_list = [orientation_q.x, orientation_q.y, orientation_q.z, orientation_q.w]

        #euler acisina cevirme
        (roll, pitch, yaw) = euler_from_quaternion(orientation_list)
        
        #z eksenindeki donus
        self.current_yaw = yaw

    def move_forward(self):
            start_x = self.current_x #anlik baslangic konumu
            target_distance = 1.0 #hedef mesafe

            move_cmd = Twist()
            move_cmd.linear.x = 0.2  #hız
            move_cmd.angular.z = 0.0 

            rate = rospy.Rate(10)
            
            #baslangic konumunu yazdir
            rospy.loginfo(f"Hareket Basladi. Baslangic X: {start_x:.2f}")

            #hedefe ulasana kadar
            while not rospy.is_shutdown():
            
                distance_moved = abs(self.current_x - start_x)
                rospy.loginfo(f"Gidilen: {distance_moved:.2f} m / Hedef: {target_distance} m")

                #kontrol
                if distance_moved >= target_distance:
                    rospy.loginfo("Hedefe ulasildi")
                    break 
            
                #ulasamadiyse devam et
                self.cmd_vel_pub.publish(move_cmd)
                rate.sleep()

            self.stop_robot()

    def turn_90_degrees(self):
        target_rad = 90 * (math.pi / 180) 
        
        turn_cmd = Twist()
        turn_cmd.linear.x = 0.0
        turn_cmd.angular.z = 0.3 #acisal hiz, donus hizi

        last_yaw = self.current_yaw
        turned_yaw = 0.0 #donulen toplam aci
        
        rate = rospy.Rate(10)
        rospy.loginfo("90 Derece Donus Basladi")

        while not rospy.is_shutdown():
            #anlik aciyi al
            current_yaw = self.current_yaw
            
            #ne kadar dondugunu hesapla
            delta_yaw = current_yaw - last_yaw
            
            #aci -3.14 ile +3.14 arasinda atlarsa duzelt
            if delta_yaw < -math.pi:
                delta_yaw += 2 * math.pi
            elif delta_yaw > math.pi:
                delta_yaw -= 2 * math.pi
            
            #toplam donusu guncelle
            turned_yaw += delta_yaw
            last_yaw = current_yaw
            
            rospy.loginfo(f"Donulen: {math.degrees(abs(turned_yaw)):.1f} derece")

            #hedefe ulastik mi kontrolu
            if abs(turned_yaw) >= target_rad:
                rospy.loginfo("90 Derece donus tamamlandi.")
                break
            
            self.cmd_vel_pub.publish(turn_cmd)
            rate.sleep()

        self.stop_robot()

    def stop_robot(self):
        #durdurmak icin sifir konum mesaji
        stop_cmd = Twist()
        stop_cmd.linear.x = 0.0
        stop_cmd.angular.z = 0.0
        self.cmd_vel_pub.publish(stop_cmd)
        rospy.sleep(1.0) #robotun durmasini bekles
        rospy.loginfo("Robot durduruldu.")

        #test icin
        #print(f"\rX: {self.current_x:.2f} m | Y: {self.current_y:.2f} m | Yaw: {self.current_yaw:.2f} rad", end="")

#calistirma blogu
if __name__ == "__main__":
    try:
        #siniftan bir nesne olustur
        controller = RobotController()

        controller.move_forward()
        controller.turn_90_degrees()
        
        #node kapanana kadar kodu acik tut
        rospy.spin()
        
    except rospy.ROSInterruptException:
        pass