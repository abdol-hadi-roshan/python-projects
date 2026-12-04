name = input("اسم تان را وارد کنید: ")
print("سلام", name)

choices = ""

while choices != "4":
    print("\n---- گزینه ها ----")
    print("1. پیدا کردن سن تان")
    print("2. چک کردن نمره امتحان")
    print("3. جدول ضرب اعداد")
    print("4. خارج شوید")

    choices = input("یک گزینه را انتخاب کنید (1-4): ")

    if choices == "1":
        birth_year = int(input("سال تولد تان را وارد کنید: "))
        print("سن شما است:", 2026 - birth_year)

    elif choices == "2":
        score = float(input("نمره تان را وارد کنید: "))
        if score >= 50:
            print("شما کامیاب هستید")
        else:
            print("دوباره تلاش کنید")

    elif choices == "3":
        num = int(input("عدد را وارد کنید: "))
        for i in range(1, 11):
            print(num, "x", i, "=", num * i)

    elif choices == "4":
        print("خداحافظ", name)

    else:
        print("انتخاب اشتباه است! دوباره تلاش کنید")
