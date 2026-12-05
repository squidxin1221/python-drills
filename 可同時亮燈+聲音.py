from machine import Pin, PWM
import time

# 1. 初始化蜂鳴器（GP14）與 LED（GP15）
buzzer = PWM(Pin(14))
led = Pin(15, Pin.OUT)

notes = [262, 294, 330, 349, 392]  # Do Re Mi Fa Sol 的頻率 (Hz)

start = time.time()
while time.time() - start < 10:
    for f in notes:
        if time.time() - start >= 10:
            break

        # 亮燈並播放音符
        led.on()
        buzzer.freq(f)
        buzzer.duty_u16(20000)
        time.sleep(0.3)

        # 暗燈並靜音
        led.off()
        buzzer.duty_u16(0)
        time.sleep(0.05)

# 結束後確保靜音與關燈
buzzer.duty_u16(0)
led.off()
print("10 秒結束")