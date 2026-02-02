# 导入Python内置的绘图库turtle，无需额外安装
import turtle

# 创建画布并设置背景色（淡粉色更贴合爱心主题）
screen = turtle.Screen()
screen.bgcolor("#ffe6f2")

# 初始化画笔（海龟）对象，设置画笔属性
pen = turtle.Turtle()
pen.pensize(3)  # 设置画笔粗细
pen.color("red")  # 画笔颜色（爱心主体红色）
pen.speed(8)  # 绘制速度（1最慢，10最快，0瞬间完成）

# 开始绘制爱心核心形状
pen.penup()  # 抬起画笔，移动时不留下轨迹
pen.goto(-50, 100)  # 移动到绘制起始位置（画布偏左上，让爱心居中）
pen.pendown()  # 落下画笔，开始绘制

# 爱心由两个圆弧+一条直线组成，通过角度和半径控制形状
pen.left(45)  # 向左旋转45度，调整绘制起始角度
pen.forward(100)  # 绘制爱心右侧斜边
pen.circle(50, 180)  # 绘制右侧圆弧（半径50，角度180度）
pen.right(90)  # 向右旋转90度，衔接左侧圆弧
pen.circle(50, 180)  # 绘制左侧圆弧（半径50，角度180度）
pen.forward(100)  # 绘制爱心左侧斜边，闭合爱心形状

# 隐藏画笔箭头，让最终效果更整洁
pen.hideturtle()

# 保持绘图窗口打开，直到手动关闭（关键：避免运行后窗口直接消失）
turtle.done()
