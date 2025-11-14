import turtle
import random
import time
import math

# 设置中文字体支持
turtle.rcParams = {"font.family": ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]}

# 屏幕设置
screen = turtle.Screen()
screen.title("生日快乐")
screen.setup(width=1.0, height=1.0)  # 全屏显示
screen.bgcolor("black")
screen.tracer(0)  # 关闭自动刷新


# 方框类
class BirthdayBox(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.speed(0)
        self.penup()
        # 随机位置
        x = random.randint(-screen.window_width() // 2 + 50, screen.window_width() // 2 - 50)
        y = random.randint(-screen.window_height() // 2 + 50, screen.window_height() // 2 - 50)
        self.goto(x, y)
        # 随机大小
        self.size = random.randint(80, 150)
        # 随机颜色
        self.box_color = (random.random(), random.random(), random.random())
        self.text_color = (random.random(), random.random(), random.random())
        # 随机移动方向和速度
        self.dx = random.uniform(-2, 2)
        self.dy = random.uniform(-2, 2)
        # 文字内容选项
        self.text_options = [
            "生日快乐！",
            "Happy Birthday!",
            "生日快乐呀！",
            "生辰快乐！",
            "祝你生日快乐！"
        ]
        self.text = random.choice(self.text_options)
        self.hideturtle()

    def move(self):
        # 移动方框
        x, y = self.pos()
        new_x = x + self.dx
        new_y = y + self.dy

        # 边界检测
        if new_x + self.size // 2 > screen.window_width() // 2 or new_x - self.size // 2 < -screen.window_width() // 2:
            self.dx *= -1
        if new_y + self.size // 2 > screen.window_height() // 2 or new_y - self.size // 2 < -screen.window_height() // 2:
            self.dy *= -1

        self.goto(new_x + self.dx, new_y + self.dy)

    def draw(self):
        # 绘制方框
        self.clear()
        self.penup()
        x, y = self.pos()

        # 绘制填充的方框
        self.goto(x - self.size // 2, y + self.size // 2)
        self.color(self.box_color)
        self.begin_fill()
        for _ in range(4):
            self.forward(self.size)
            self.right(90)
        self.end_fill()

        # 绘制边框
        self.penup()
        self.goto(x - self.size // 2, y + self.size // 2)
        self.pendown()
        self.color("white")
        self.pensize(2)
        for _ in range(4):
            self.forward(self.size)
            self.right(90)
        self.penup()

        # 绘制文字
        self.goto(x, y - 10)  # 稍微调整文字位置
        self.color(self.text_color)
        font_size = max(12, int(self.size * 0.25))  # 根据方框大小调整字体
        self.write(self.text, align="center", font=("SimHei", font_size, "bold"))


# 创建方框列表
boxes = []
spawn_rate = 50  # 控制生成速度，数值越大生成越慢
counter = 0

try:
    while True:
        # 定期添加新方框
        counter += 1
        if counter % spawn_rate == 0:
            boxes.append(BirthdayBox())
            # 随着时间推移加快生成速度
            if spawn_rate > 5:
                spawn_rate -= 1

        # 移动和绘制所有方框
        for box in boxes:
            box.move()
            box.draw()

        screen.update()
        time.sleep(0.01)

except turtle.Terminator:
    print("程序已退出")
except Exception as e:
    print(f"发生错误: {e}")