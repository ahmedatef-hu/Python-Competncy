# num1 = float(input("Frist Number: "));
# opr = input("Operstion: ");
# num2 = float(input("Second Number: "));

# match opr:
#     case '+':
#         print("Result = ",num1 + num2);
#     case '-':
#         print("Result = ",num1 - num2);
#     case '*':
#             print("Result = ",num1 * num2);
#     case '/':
#             print("Result = ",num1 / num2);


# num = int(input("Enter Number: "));

# if num <= 1:
#     print(num, " not Prime Number");
# else:
#     isPrime = True
#     for i in range(2, int(num ** 0.5) + 1):
#         if(num % i == 0):
#             isPrime = False

# if isPrime == True:
#     print(num, "Prime Number");
# else:
#     print(num, "not Prime Number");





# import turtle

# pen = turtle.Turtle()
# pen.pensize(6)
# pen.speed(3)

# # --- رسم حرف A ---
# pen.color("red")
# pen.penup()
# pen.goto(-180, 0)
# pen.pendown()
# pen.left(75)
# pen.forward(100)
# pen.right(150)
# pen.forward(100)
# pen.backward(40)
# pen.right(105)
# pen.forward(30)

# # --- رسم حرف H ---
# pen.color("blue")
# pen.penup()
# pen.goto(-110, 0)
# pen.setheading(90)
# pen.pendown()
# pen.forward(95)
# pen.backward(47)
# pen.right(90)
# pen.forward(40)
# pen.left(90)
# pen.forward(47)
# pen.backward(95)

# # --- رسم حرف M ---
# pen.color("green")
# pen.penup()
# pen.goto(-40, 0)
# pen.setheading(90)
# pen.pendown()
# pen.forward(95)
# pen.right(145)
# pen.forward(55)
# pen.left(110)
# pen.forward(55)
# pen.right(145)
# pen.forward(95)

# # --- رسم حرف E ---
# pen.color("purple")
# pen.penup()
# pen.goto(50, 0)
# pen.setheading(90)
# pen.pendown()
# pen.forward(95)
# pen.right(90)
# pen.forward(45)
# pen.backward(45)
# pen.right(90)
# pen.forward(47)
# pen.left(90)
# pen.forward(35)
# pen.backward(35)
# pen.right(90)
# pen.forward(48)
# pen.left(90)
# pen.forward(45)

# # --- رسم حرف D ---
# pen.color("orange")
# pen.penup()
# pen.goto(120, 0)
# pen.setheading(90)
# pen.pendown()
# pen.forward(95)
# pen.right(90)
# pen.circle(-47.5, 180)

# pen.hideturtle()
# turtle.done()


# word = str(input("Enter Word: "));
# count = 0;
# for i in range(0,len(word)):
#     if(word[i] != " "):
#         count += 1 ;
# print(count);


# word = str(input("Enter Word: "));
# reverse = "";
# for l in word:
#     reverse = l + reverse

# print(reverse)



# import turtle
# import time

# # إعداد الشاشة
# screen = turtle.Screen()
# screen.bgcolor("lightblue")
# screen.title("دبدوب بيتحرك")

# # إيقاف التحديث التلقائي عشان الحركة تبقى ناعمة
# screen.tracer(0)

# bear = turtle.Turtle()
# bear.hideturtle()

# # دالة لرسم الدبدوب في مكان معين (x, y)
# def draw_bear(x, y):
#     bear.clear()
    
#     # الودان
#     for ear_x in [x - 45, x + 45]:
#         bear.penup()
#         bear.goto(ear_x, y + 40)
#         bear.pendown()
#         bear.color("saddlebrown")
#         bear.begin_fill()
#         bear.circle(20)
#         bear.end_fill()

#     # الوش
#     bear.penup()
#     bear.goto(x, y - 40)
#     bear.pendown()
#     bear.color("sienna")
#     bear.begin_fill()
#     bear.circle(55)
#     bear.end_fill()

#     # العيون
#     for eye_x in [x - 20, x + 20]:
#         bear.penup()
#         bear.goto(eye_x, y + 15)
#         bear.pendown()
#         bear.color("black")
#         bear.begin_fill()
#         bear.circle(6)
#         bear.end_fill()

#     # المناخير
#     bear.penup()
#     bear.goto(x, y - 5)
#     bear.pendown()
#     bear.color("black")
#     bear.begin_fill()
#     bear.circle(8)
#     bear.end_fill()

# # حلقة الحركة (يمين وشمال)
# x_pos = 0
# speed = 3

# while True:
#     draw_bear(x_pos, 0)
#     screen.update()  # تحديث الشاشة بعد الرسم
    
#     x_pos += speed
#     # عكس الاتجاه لما يوصل لحافة الشاشة
#     if x_pos > 200 or x_pos < -200:
#         speed = -speed
        
#     time.sleep(0.02)



# import turtle
# import time

# # إعداد الشاشة
# screen = turtle.Screen()
# screen.bgcolor("lightblue")
# screen.title("دبدوب بيكتب Ahmed")
# screen.tracer(0)

# # قلم رسم الدبدوب
# bear = turtle.Turtle()
# bear.hideturtle()

# # قلم كتابة الاسم
# writer = turtle.Turtle()
# writer.hideturtle()
# writer.penup()
# writer.color("darkblue")

# def draw_bear(x, y):
#     bear.clear()
#     for ear_x in [x - 45, x + 45]:
#         bear.penup()
#         bear.goto(ear_x, y + 40)
#         bear.pendown()
#         bear.color("saddlebrown")
#         bear.begin_fill()
#         bear.circle(20)
#         bear.end_fill()

#     # الوش
#     bear.penup()
#     bear.goto(x, y - 40)
#     bear.pendown()
#     bear.color("sienna")
#     bear.begin_fill()
#     bear.circle(55)
#     bear.end_fill()

#     # العيون
#     for eye_x in [x - 20, x + 20]:
#         bear.penup()
#         bear.goto(eye_x, y + 15)
#         bear.pendown()
#         bear.color("black")
#         bear.begin_fill()
#         bear.circle(6)
#         bear.end_fill()

#     # المناخير
#     bear.penup()
#     bear.goto(x, y - 5)
#     bear.pendown()
#     bear.color("black")
#     bear.begin_fill()
#     bear.circle(8)
#     bear.end_fill()

# # متغيرات الحركة والكتابة
# x_pos = -150
# speed = 3
# name = "Ahmed Atef"
# letters_shown = 0
# frame_count = 0

# while True:
#     # 1. تحريك الدبدوب
#     draw_bear(x_pos, 40)
#     x_pos += speed
#     if x_pos > 150 or x_pos < -150:
#         speed = -speed

#     # 2. كتابة الاسم حرف بحرف كل 15 لفة
#     frame_count += 1
#     if frame_count % 15 == 0 and letters_shown < len(name):
#         letters_shown += 1
#         writer.clear()
#         writer.goto(0, -100)
#         writer.write(name[:letters_shown], align="center", font=("Arial", 36, "bold"))

#     screen.update()
#     time.sleep(0.02)
