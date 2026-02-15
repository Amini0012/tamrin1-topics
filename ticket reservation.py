import tkinter as tk
from tkinter import ttk

# مسیرها و قیمت‌ها
routes = {
    "تهران → قاین": 500000,
    "مشهد → قاین": 370000,
    "بیرجند → قاین": 200000,
}

# -----------------------
# تابع ورود اطلاعات مشتری
def enter_customer_info():
    if not route_var.get():
        show_message("خطا ❌", "لطفاً ابتدا مسیر را انتخاب کنید.")
        return

    info_win = tk.Toplevel(root)
    info_win.title("اطلاعات مشتری 🧾")
    info_win.geometry("400x450")
    info_win.configure(bg="#f9f9f9")

    tk.Label(info_win, text="فرم اطلاعات مسافر", font=("B Nazanin", 14, "bold"), bg="#f9f9f9").pack(pady=10)

    # نام
    tk.Label(info_win, text="نام:", font=("B Nazanin", 12), bg="#f9f9f9").pack()
    name_var = tk.StringVar()
    tk.Entry(info_win, textvariable=name_var, font=("B Nazanin", 12)).pack(pady=5)

    # نام خانوادگی
    tk.Label(info_win, text="نام خانوادگی:", font=("B Nazanin", 12), bg="#f9f9f9").pack()
    family_var = tk.StringVar()
    tk.Entry(info_win, textvariable=family_var, font=("B Nazanin", 12)).pack(pady=5)

    # کد ملی
    tk.Label(info_win, text="کد ملی:", font=("B Nazanin", 12), bg="#f9f9f9").pack()
    national_id_var = tk.StringVar()
    tk.Entry(info_win, textvariable=national_id_var, font=("B Nazanin", 12)).pack(pady=5)

    # شماره تماس
    tk.Label(info_win, text="شماره تماس:", font=("B Nazanin", 12), bg="#f9f9f9").pack()
    phone_var = tk.StringVar()
    tk.Entry(info_win, textvariable=phone_var, font=("B Nazanin", 12)).pack(pady=5)

    # انتخاب صندلی
    tk.Label(info_win, text="انتخاب صندلی:", font=("B Nazanin", 12), bg="#f9f9f9").pack(pady=5)
    seat_var = tk.StringVar()
    seat_combo = ttk.Combobox(info_win, textvariable=seat_var, values=[f"صندلی {i}" for i in range(1, 21)], state="readonly")
    seat_combo.pack(pady=5)

    # دکمه تأیید
    def confirm_info():
        if not (name_var.get() and family_var.get() and national_id_var.get() and phone_var.get() and seat_var.get()):
            show_message("خطا ❌", "لطفاً تمام اطلاعات را تکمیل کنید.")
            return

        tickets = int(tickets_var.get())
        total_price = routes[route_var.get()] * tickets

        # رفتن به مرحله پرداخت
        open_payment_gateway(
            route_var.get(),
            tickets,
            total_price,
            name_var.get(),
            family_var.get(),
            national_id_var.get(),
            phone_var.get(),
            seat_var.get(),
        )
        info_win.destroy()

    ttk.Button(info_win, text="ادامه به پرداخت 💳", command=confirm_info).pack(pady=15)


# -----------------------
# شبیه‌سازی درگاه پرداخت
def open_payment_gateway(route, tickets, total, name, family, national_id, phone, seat):
    pay_win = tk.Toplevel(root)
    pay_win.title("درگاه پرداخت بانکی 💳")
    pay_win.geometry("400x350")
    pay_win.configure(bg="#fffaf0")

    tk.Label(pay_win, text="پرداخت آنلاین", font=("B Nazanin", 14, "bold"), bg="#fffaf0", fg="darkblue").pack(pady=10)

    # شماره کارت
    tk.Label(pay_win, text="شماره کارت (16 رقم):", font=("B Nazanin", 12), bg="#fffaf0").pack()
    card_var = tk.StringVar()
    tk.Entry(pay_win, textvariable=card_var, font=("B Nazanin", 12)).pack(pady=5)

    # CVV2
    tk.Label(pay_win, text="CVV2:", font=("B Nazanin", 12), bg="#fffaf0").pack()
    cvv_var = tk.StringVar()
    tk.Entry(pay_win, textvariable=cvv_var, font=("B Nazanin", 12), width=10).pack(pady=5)

    # تاریخ انقضا
    tk.Label(pay_win, text="تاریخ انقضا (MM/YY):", font=("B Nazanin", 12), bg="#fffaf0").pack()
    exp_var = tk.StringVar()
    tk.Entry(pay_win, textvariable=exp_var, font=("B Nazanin", 12), width=8).pack(pady=5)

    # دکمه پرداخت
    def process_payment():
        if len(card_var.get()) == 16 and cvv_var.get().isdigit() and exp_var.get():
            pay_win.destroy()
            show_receipt(route, tickets, total, name, family, national_id, phone, seat)
        else:
            show_message("خطا ❌", "اطلاعات کارت صحیح نیست!")

    ttk.Button(pay_win, text=f"پرداخت {total:,} تومان ✅", command=process_payment).pack(pady=20)
# -----------------------
# نمایش پیام
def show_message(title, msg):
    popup = tk.Toplevel(root)
    popup.title(title)
    popup.geometry("300x150")
    popup.configure(bg="#f9f9f9")
    tk.Label(popup, text=msg, font=("B Nazanin", 12), bg="#f9f9f9").pack(expand=True)
    ttk.Button(popup, text="باشه", command=popup.destroy).pack(pady=10)


# -----------------------
# نمایش رسید رزرو
def show_receipt(route, tickets, total, name, family, national_id, phone, seat):
    receipt = tk.Toplevel(root)
    receipt.title("رسید رزرو 🎫")
    receipt.geometry("400x380")
    receipt.configure(bg="#f0faff")

    tk.Label(receipt, text="✅ پرداخت و رزرو شما با موفقیت انجام شد!", font=("B Nazanin", 13, "bold"),
             bg="#f0faff", fg="green").pack(pady=15)

    tk.Label(receipt, text=f"نام: {name} {family}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"کد ملی: {national_id}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"شماره تماس: {phone}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"مسیر: {route}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"صندلی: {seat}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"تعداد بلیط: {tickets}", font=("B Nazanin", 12), bg="#f0faff").pack(pady=5)
    tk.Label(receipt, text=f"مبلغ کل: {total:,} تومان", font=("B Nazanin", 12, "bold"), fg="blue", bg="#f0faff").pack(pady=10)

    ttk.Button(receipt, text="بستن", command=receipt.destroy).pack(pady=10)


# -----------------------
# پنجره اصلی
root = tk.Tk()
root.title("سیستم رزرو بلیط آنلاین ✈️")
root.geometry("450x350")
root.configure(bg="#e6f2ff")

style = ttk.Style(root)
style.theme_use("clam")

style.configure("TLabel", background="#e6f2ff", font=("B Nazanin", 12))
style.configure("TButton", font=("B Nazanin", 12), padding=6)
style.configure("TCombobox", padding=5)

# عنوان
tk.Label(root, text="🎟️ سیستم رزرو بلیط آنلاین", font=("B Nazanin", 16, "bold"),
         bg="#e6f2ff", fg="#004080").pack(pady=15)

# انتخاب مسیر
tk.Label(root, text="انتخاب مسیر:", font=("B Nazanin", 12), bg="#e6f2ff").pack()
route_var = tk.StringVar()
route_menu = ttk.Combobox(root, textvariable=route_var, values=list(routes.keys()), state="readonly", font=("B Nazanin", 12))
route_menu.pack(pady=5)

# تعداد بلیط
tk.Label(root, text="تعداد بلیط:", font=("B Nazanin", 12), bg="#e6f2ff").pack()
tickets_var = tk.StringVar(value="1")
tickets_spin = ttk.Spinbox(root, from_=1, to=10, textvariable=tickets_var, width=5, font=("B Nazanin", 12))
tickets_spin.pack(pady=5)

# دکمه رزرو
reserve_btn = ttk.Button(root, text="🚀 ادامه به اطلاعات مشتری", command=enter_customer_info)
reserve_btn.pack(pady=20)

root.mainloop()

