Step 1：USB 连接与验证

    用 USB 数据线连接手机与电脑
    打开命令提示符（Win+R → 输入cmd → 回车）
    执行命令：adb devices
    手机弹出授权提示，勾选始终允许此计算机并确认
    看到设备序列号显示为device状态，表示连接成功

Step 2：切换到无线模式

    执行命令：adb tcpip 5555（5555 为默认端口，可自定义未占用端口）
    提示restarting in TCP mode port: 5555表示成功

Step 3：获取手机 IP 地址

    手机端：设置 → WLAN → 点击当前连接 WiFi → 查看IP 地址（如 192.168.1.105）
    或电脑端执行：adb shell ip addr show wlan0（需 USB 连接状态）

Step 4：无线连接

    断开 USB 数据线
    执行命令：adb connect 手机IP:5555（如adb connect 192.168.1.105:5555）
    提示connected to 192.168.1.105:5555表示成功




Step 1：开启无线调试

    开发者选项中找到并开启无线调试
    点击配对设备（使用配对码）
    记录：IP 地址 + 端口（如192.168.1.106:37881）、6 位配对码（如623206）

Step 2：配对连接

    电脑端执行配对命令：
    plaintext

    adb pair 手机IP:配对端口 配对码

    示例：adb pair 192.168.1.106:37881 623206
    提示Successfully paired to 192.168.1.106:37881 [guid=...]表示配对成功

Step 3：建立调试连接

    回到手机无线调试页面，查看IP 地址 + 调试端口（可能变化）
    执行命令：adb connect 手机IP:调试端口
    验证：adb devices显示设备在线


