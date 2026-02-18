import flet as ft

# متغيرات عامة لتخزين حالة الآلة الحاسبة
first_num = 0
operation = ""
new_num = True
text_field = None  # تعريف حقل النص كمتغير عام


# دالة لعرض الأرقام على الشاشة
def set_number(e, num):
    global new_num
    if new_num:
        text_field.value = ""
        new_num = False
    text_field.value += str(num)
    e.page.update()


# دالة لتحديد العملية الحسابية
def set_op(e, op):
    global first_num, operation, new_num
    try:
        first_num = float(text_field.value)
    except ValueError:
        first_num = 0
    operation = op
    new_num = True


# دالة لتنفيذ الحساب
def calculate(e):
    global first_num, operation, new_num
    try:
        second_num = float(text_field.value)
    except ValueError:
        second_num = 0

    if operation == "+":
        result = first_num + second_num
    elif operation == "-":
        result = first_num - second_num
    elif operation == "*":
        result = first_num * second_num
    elif operation == "/":
        if second_num == 0:
            text_field.value = "خطأ: قسمة على صفر"
            e.page.update()
            return
        else:
            result = first_num / second_num
    else:
        return

    text_field.value = str(result)
    new_num = True
    e.page.update()


# دالة لمسح الشاشة (زر C)
def clear(e):
    global new_num
    text_field.value = "0"
    new_num = True
    e.page.update()


# دالة لحذف آخر رقم (زر <-)
def backspace(e):
    if len(text_field.value) > 1:
        text_field.value = text_field.value[:-1]
    else:
        text_field.value = "0"
    e.page.update()


def main(page):
    global text_field

    page.title = "آلة حاسبة (نسخة قديمة جداً)"
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"

    text_field = ft.TextField(
        value="0",
        text_align="right",
        width=320,
        height=70,
        text_size=40,
        read_only=True,
    )

    # --- تعريف الأزرار ---
    btn_clear = ft.ElevatedButton("C", on_click=lambda e: clear(e), width=70, height=50)
    btn_back = ft.ElevatedButton("<-", on_click=lambda e: backspace(e), width=70, height=50)
    btn_div = ft.ElevatedButton("/", on_click=lambda e: set_op(e, "/"), width=70, height=50)
    btn_mul = ft.ElevatedButton("*", on_click=lambda e: set_op(e, "*"), width=70, height=50)
    btn_sub = ft.ElevatedButton("-", on_click=lambda e: set_op(e, "-"), width=70, height=50)
    btn_add = ft.ElevatedButton("+", on_click=lambda e: set_op(e, "+"), width=70, height=50)
    btn_eq = ft.ElevatedButton("=", on_click=lambda e: calculate(e), width=70, height=50)

    # --- تنظيم الأزرار في صفوف ---
    row1 = ft.Row([btn_clear, btn_back, btn_div, btn_mul], alignment="center")
    row2 = ft.Row([ft.ElevatedButton("7", on_click=lambda e: set_number(e, 7), width=70, height=50),
                   ft.ElevatedButton("8", on_click=lambda e: set_number(e, 8), width=70, height=50),
                   ft.ElevatedButton("9", on_click=lambda e: set_number(e, 9), width=70, height=50),
                   btn_sub], alignment="center")
    row3 = ft.Row([ft.ElevatedButton("4", on_click=lambda e: set_number(e, 4), width=70, height=50),
                   ft.ElevatedButton("5", on_click=lambda e: set_number(e, 5), width=70, height=50),
                   ft.ElevatedButton("6", on_click=lambda e: set_number(e, 6), width=70, height=50),
                   btn_add], alignment="center")
    row4 = ft.Row([ft.ElevatedButton("1", on_click=lambda e: set_number(e, 1), width=70, height=50),
                   ft.ElevatedButton("2", on_click=lambda e: set_number(e, 2), width=70, height=50),
                   ft.ElevatedButton("3", on_click=lambda e: set_number(e, 3), width=70, height=50),
                   btn_eq], alignment="center")
    row5 = ft.Row([ft.ElevatedButton(".", on_click=lambda e: set_number(e, '.'), width=70, height=50),
                   ft.ElevatedButton("0", on_click=lambda e: set_number(e, 0), width=145, height=50),
                   ft.ElevatedButton("00", on_click=lambda e: set_number(e, '00'), width=70, height=50)],
                  alignment="center")

    page.add(
        ft.Column(
            [
                text_field,
                row1,
                row2,
                row3,
                row4,
                row5,
            ],
            alignment="center",
            horizontal_alignment="center",
        )
    )


# تشغيل التطبيق
ft.app(target=main)
