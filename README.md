Robot Hareket Kontrolü & Odometry Subscriber (ROS)

Bu paket, iki zorunlu görevi karşılayacak şekilde hazırlanmıştır:

## 1) Robot Hareket Kontrolü (Zorunlu)

Node, aşağıdaki davranışları sırasıyla uygular:

1. Robot **ileri doğru** hareket eder
2. **5 saniye** sonra **durur**
3. Olduğu yerde **90 derece** döner
4. Tekrar **durur**

### Teknik Gereksinimler
- `/cmd_vel` topic’i kullanılmaktadır
- `geometry_msgs/Twist` mesajı yayınlanmaktadır

### Kullanılan Topic / Mesaj
- **Publish**: `/cmd_vel`
- **Mesaj tipi**: `geometry_msgs/Twist`

## 2) Odometry Subscriber (Zorunlu)

Node, aşağıdaki topic’i dinleyerek robotun konum/orientasyon bilgisini terminale yazdırır:

- Topic: `/odom`
- Mesaj tipi: `nav_msgs/Odometry`

Terminale yazdırılan bilgiler:
- **X**
- **Y**
- **Yaw (heading)**

### Kullanılan Topic / Mesaj
- **Subscribe**: `/odom`
- **Mesaj tipi**: `nav_msgs/Odometry`

## Kurulum

Bu proje bir ROS (catkin) paketi olarak tasarlanmıştır.

```bash
cd ~/catkin_ws/src
# paketi buraya ekle (klonla / kopyala)
cd ~/catkin_ws
catkin_make
source devel/setup.bash
