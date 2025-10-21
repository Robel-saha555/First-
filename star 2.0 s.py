

Armstrong number checker	Loop + power logic
2️⃣	Prime number checker	Loop + condition
3️⃣	Print all primes in range	Nested loop
4️⃣	Fibonacci series	Loop / recursion
5️⃣	Find GCD & LCM	Math logic
6️⃣	Convert decimal to binary	Conversion logic
7️⃣	Number guessing game	Random + loop
8️⃣	Basic calculator app	Function + input
9️⃣	To-Do list (text file)	File handling
🔟	Login system	Input + condition + file                                                                                                        valo kore code dibe. protiti problemer ak kother code tao dibe sheshe. protita problemer protita liner sohujvabe bekha dibe banglay




🔢 1️⃣ Armstrong Number Checker
লজিক: Loop + Power
বর্ণনা:
একটি সংখ্যা Armstrong number কিনা তা চেক করা হয় এইভাবে: সংখ্যার প্রতিটি digit-এর কিউব (বা digit-এর সংখ্যা অনুযায়ী power) বের করে যোগফল মূল সংখ্যার সমান হলে, সেটা Armstrong number।

✅ উদাহরণ:
153 → 1³ + 5³ + 3³ = 1 + 125 + 27 = 153 → ✅ Armstrong

370 → 3³ + 7³ + 0³ = 27 + 343 + 0 = 370 → ✅ Armstrong

123 → ❌ Not Armstrong


num = int(input("একটি সংখ্যা লিখো: "))

# মূল সংখ্যাটি আলাদা করে রাখি, পরে তুলনা করার জন্য
original = num

# সংখ্যা কত সংখ্যার (digit), তা বের করি
order = len(str(num))

# শুরুতে result 0
result = 0

# লুপ চালিয়ে প্রতিটি digit এর power যোগ করি
while num > 0:
    digit = num % 10         # শেষ digit বের করি
    result += digit ** order # সেই digit এর power যোগ করি
    num = num // 10          # শেষ digit কেটে দিই

# তুলনা করি, result == original কিনা
if result == original:
    print("✅ এটি একটি Armstrong সংখ্যা।")
else:
    print("❌ এটি Armstrong সংখ্যা নয়।")
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
num = int(input(...))	ইউজারের কাছ থেকে একটি সংখ্যা নিই
original = num	সেই সংখ্যাটি সংরক্ষণ করি, পরে তুলনা করার জন্য
order = len(str(num))	সংখ্যাটি কয়টি digit-এর তা বের করি
result = 0	এখানে আমরা প্রতিটি digit-এর power যোগ করব
while num > 0:	যতক্ষণ না সব digit শেষ হচ্ছে, লুপ চলবে
digit = num % 10	সংখ্যার শেষ digit বের করি
result += digit ** order	সেই digit এর power যোগ করি result-এ
num = num // 10	শেষ digit বাদ দিয়ে পরের digit-এ যাই
if result == original:	যদি যোগফল মূল সংখ্যার সমান হয়, তবে Armstrong
else:	না হলে, Armstrong নয়
📌 এক কথায় কোড সারাংশ:
"একটি সংখ্যার প্রতিটি digit-এর power যোগ করে যদি মূল সংখ্যার সমান হয়, তবে তা Armstrong number।"




লজিক: Loop + Condition
বর্ণনা:
প্রাইম সংখ্যা হলো এমন একটি সংখ্যা, যার ১ ও নিজে ছাড়া আর কোনো ভাগ (divisor) নেই।

✅ উদাহরণ:
2 → Prime

3 → Prime

4 → Not Prime (কারণ 2 দিয়ে ভাগ যায়)

11 → Prime

12 → Not Prime



num = int(input("একটি সংখ্যা লিখো: "))

# ১ বা তার চেয়ে ছোট হলে Prime নয়
if num <= 1:
    print("❌ এটি Prime সংখ্যা নয়।")
else:
    # ধরে নিই সংখ্যা Prime
    is_prime = True
    
    # 2 থেকে num-1 পর্যন্ত লুপ চালাই
    for i in range(2, num):
        if num % i == 0:   # যদি i দিয়ে ভাগ যায়
            is_prime = False
            break          # আর চেক করার দরকার নেই

    # ফলাফল দেখাই
    if is_prime:
        print("✅ এটি একটি Prime সংখ্যা।")
    else:
        print("❌ এটি Prime সংখ্যা নয়।")
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
num = int(input(...))	ইউজার থেকে সংখ্যা নিই
if num <= 1:	১ বা তার কম হলে প্রাইম নয়
is_prime = True	শুরুতে ধরে নেই এটি প্রাইম
for i in range(2, num):	২ থেকে num-1 পর্যন্ত চেক করি
if num % i == 0:	যদি কোনো সংখ্যা দিয়ে ভাগ যায়
is_prime = False	প্রাইম নয় বলে ধরে নেই
break	চেক করা বন্ধ করি
if is_prime:	যদি কোনো সংখ্যা দিয়ে ভাগ না যায়
print(...)	ফলাফল দেখাই
📌 এক কথায় কোড সারাংশ:
"যদি একটি সংখ্যা ১ ও নিজে ছাড়া আর কোনো সংখ্যা দিয়ে ভাগ না যায়, তবে তা Prime।"

👉 এখন চাইলে আমি তোমার জন্য 3️⃣ Print all primes in range সমস্যাটি solve করতে পারি। যদি প্রস্তুত থাকো, বলো — আমি শুরু করি!



🔢 3️⃣ Print All Prime Numbers in a Range
লজিক: Nested Loop
বর্ণনা:
একটি নির্দিষ্ট রেঞ্জের মধ্যে (ধরা যাক ১ থেকে ১০০), যতগুলো প্রাইম নাম্বার আছে, সেগুলো প্রিন্ট করবো। এজন্য প্রতিটি সংখ্যাকে আলাদা করে চেক করতে হবে — এটি প্রাইম কিনা।

✅ Python কোড (সহ বাংলায় ব্যাখ্যা):
# ইউজার থেকে রেঞ্জের শুরু ও শেষ ইনপুট নিই
start = int(input("রেঞ্জের শুরু সংখ্যা দিন: "))
end = int(input("রেঞ্জের শেষ সংখ্যা দিন: "))

print(f"{start} থেকে {end} পর্যন্ত প্রাইম নাম্বারগুলো হলো:")

# রেঞ্জের প্রতিটি সংখ্যার জন্য
for num in range(start, end + 1):
    if num > 1:  # 1 এর নিচের সংখ্যা প্রাইম নয়
        is_prime = True
        # 2 থেকে num-1 পর্যন্ত চেক করি
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        # যদি প্রাইম হয়, প্রিন্ট করি
        if is_prime:
            print(num)
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
start = int(input(...))	ইউজারের কাছ থেকে রেঞ্জের শুরু নিই
end = int(input(...))	ইউজারের কাছ থেকে রেঞ্জের শেষ নিই
for num in range(start, end + 1):	start থেকে end পর্যন্ত লুপ চালাই
if num > 1:	১ এর নিচের সংখ্যা বাদ দিই
is_prime = True	ধরেই নিই এটি প্রাইম
for i in range(2, num):	২ থেকে num-1 পর্যন্ত চেক করি
if num % i == 0:	যদি ভাগ যায়, তাহলে প্রাইম নয়
is_prime = False	প্রাইম নয় ধরে নিই
break	লুপ বন্ধ করি
if is_prime:	যদি প্রাইম হয়
print(num)	প্রিন্ট করি
📝 উদাহরণ ইনপুট-আউটপুট:
রেঞ্জের শুরু সংখ্যা দিন: 10  
রেঞ্জের শেষ সংখ্যা দিন: 20  

10 থেকে 20 পর্যন্ত প্রাইম নাম্বারগুলো হলো:
11  
13  
17  
19
📌 এক কথায় কোড সারাংশ:
"প্রতিটি সংখ্যাকে চেক করে দেখা — সেটি অন্য কোনো সংখ্যা দিয়ে ভাগ যায় কি না। যদি না যায়, তাহলে সেটি প্রাইম।"

🔜 এরপর কি আমরা 4️⃣ Fibonacci Series (loop / recursion) করতে চাই?
বললেই শুরু করি!


🌀 4️⃣ Fibonacci Series Generator
লজিক: Loop / Recursion
বর্ণনা:
Fibonacci সিরিজ এমন একটি সংখ্যা সিরিজ, যেখানে প্রতিটি সংখ্যা আগের দুইটি সংখ্যার যোগফল। সিরিজটি এমন হয়:

0, 1, 1, 2, 3, 5, 8, 13, ...
✅ প্রথমে: Loop দিয়ে Fibonacci Series (Iterative Method)
# ইউজার থেকে কয়টি সংখ্যা চাই, সেটা নিই
n = int(input("Fibonacci সিরিজে কয়টি সংখ্যা দেখতে চাও? "))

# প্রথম দুটি সংখ্যা নির্ধারণ করি
a, b = 0, 1

# সিরিজ প্রিন্ট করি
print("Fibonacci সিরিজ:")
for i in range(n):
    print(a)
    a, b = b, a + b  # পরবর্তী দুইটি সংখ্যা নির্ধারণ করি
📘 প্রতিটি লাইনের ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
n = int(input(...))	ইউজার কয়টি সংখ্যা চাইছে, তা নিই
a, b = 0, 1	শুরু করি ০ এবং ১ দিয়ে
for i in range(n):	n বার লুপ চালাই
print(a)	বর্তমান সংখ্যা প্রিন্ট করি
a, b = b, a + b	নতুন a = পুরানো b, নতুন b = a + b
📌 এক কথায় সারাংশ (Loop version):
"প্রথমে ০ ও ১ দিয়ে শুরু করে, প্রতিবার আগের দুই সংখ্যার যোগফল দিয়ে সিরিজ বানানো।"

✅ Bonus: Recursion দিয়ে Fibonacci (অতিরিক্ত চ্যালেঞ্জ)
# Recursive ফাংশন দিয়ে
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# ইউজার ইনপুট
count = int(input("কতটি Fibonacci সংখ্যা দেখতে চাও? "))

print("Fibonacci সিরিজ (recursion):")
for i in range(count):
    print(fibonacci(i))
📌 এই পদ্ধতি সুন্দর কিন্তু ধীর (slow) হয় বড় ইনপুটে, কারণ একই মান বারবার গণনা হয়।

🔜 এখন যদি তুমি চাও, আমি 5️⃣ GCD & LCM Calculator সমস্যাটি শুরু করতে পারি।
বললেই শুরু করছি!



🔢 5️⃣ Find GCD & LCM of Two Numbers
লজিক: Math Logic
বর্ণনা:

GCD (Greatest Common Divisor): দুটি সংখ্যার মধ্যে সবচেয়ে বড় সংখ্যা যা দুইটি সংখ্যাকেই নিঃশেষে ভাগ করতে পারে।

LCM (Least Common Multiple): সবচেয়ে ছোট সংখ্যা যা দুটি সংখ্যার গুণিতক।

✅ Python কোড (সহ বাংলায় ব্যাখ্যা):
# ইউজার থেকে দুটি সংখ্যা নিই
a = int(input("প্রথম সংখ্যা লিখো: "))
b = int(input("দ্বিতীয় সংখ্যা লিখো: "))

# প্রথমে GCD বের করি
def find_gcd(x, y):
    while y != 0:
        x, y = y, x % y
    return x

gcd = find_gcd(a, b)

# LCM এর ফর্মুলা: (a * b) // GCD
lcm = (a * b) // gcd

# ফলাফল দেখাই
print(f"📌 GCD: {gcd}")
print(f"📌 LCM: {lcm}")
📘 প্রতিটি লাইনের ব্যাখ্যা (সহজ বাংলায়):
লাইন	ব্যাখ্যা
a = int(input(...))	ইউজারের কাছ থেকে প্রথম সংখ্যা নিই
b = int(input(...))	দ্বিতীয় সংখ্যা নিই
def find_gcd(x, y):	GCD বের করার ফাংশন তৈরি করি
while y != 0:	যতক্ষণ y শূন্য না হয়
x, y = y, x % y	Euclidean Algorithm প্রয়োগ করি
return x	GCD রিটার্ন করি
gcd = find_gcd(a, b)	ফাংশন কল করে GCD নিই
lcm = (a * b) // gcd	GCD দিয়ে LCM বের করি
print(...)	ফলাফল প্রিন্ট করি
📝 উদাহরণ ইনপুট-আউটপুট:
প্রথম সংখ্যা লিখো: 12  
দ্বিতীয় সংখ্যা লিখো: 18  

📌 GCD: 6  
📌 LCM: 36
📌 এক কথায় সারাংশ:
"GCD বের করতে Euclidean Algorithm এবং LCM বের করতে (a × b) ÷ GCD সূত্র ব্যবহার করি।"

🔜 এখন চাইলে আমি তোমার জন্য 6️⃣ Convert Decimal to Binary সমস্যাটি লিখে ব্যাখ্যা করতে পারি।
তুমি বললেই আমি শুরু করছি



#💻 6️⃣ Convert Decimal to Binary
লজিক: Conversion Logic (Loop / Built-in Function)
বর্ণনা:
একটি দশমিক (Decimal) সংখ্যা (যেমন: 10, 25) কে বাইনারি (Binary) সংখ্যায় রূপান্তর করবো।

✅ Python কোড – Loop দিয়ে Binary Conversion:
# ইউজার থেকে দশমিক সংখ্যা নিই
decimal = int(input("একটি দশমিক সংখ্যা দাও: "))

# Binary সংখ্যা রাখার জন্য খালি স্ট্রিং
binary = ""

# দশমিক যতক্ষণ 0 না হয়
while decimal > 0:
    remainder = decimal % 2           # 2 দিয়ে ভাগ করলে ভাগশেষ
    binary = str(remainder) + binary  # ডান পাশে যোগ করি
    decimal = decimal // 2            # ভাগফল দিয়ে আবার চালাই

# প্রিন্ট করি রেজাল্ট
print("বাইনারি রূপ:", binary)
📘 প্রতিটি লাইনের ব্যাখ্যা (সহজ বাংলায়):
লাইন	ব্যাখ্যা
decimal = int(input(...))	ইউজার থেকে ইনপুট নিই
binary = ""	খালি স্ট্রিং দিয়ে শুরু করি
while decimal > 0:	যতক্ষণ না দশমিক সংখ্যা শেষ হয়
remainder = decimal % 2	২ দিয়ে ভাগ করলে ভাগশেষ পাওয়া যায় (0 বা 1)
binary = str(remainder) + binary	প্রতিবারের ভাগশেষ সামনে যোগ করি
decimal = decimal // 2	সংখ্যাটিকে ২ দিয়ে ভাগ করি পরবর্তী ধাপের জন্য
print(...)	বাইনারি ফলাফল দেখাই
📝 উদাহরণ ইনপুট-আউটপুট:
একটি দশমিক সংখ্যা দাও: 10  
বাইনারি রূপ: 1010
🔁 Bonus: Built-in Function দিয়ে (সহজ পদ্ধতি):
num = int(input("দশমিক সংখ্যা দাও: "))
print("বাইনারি:", bin(num)[2:])
🔹 এখানে bin() ফাংশন দিয়ে সরাসরি বাইনারি রূপ পাওয়া যায়, তবে এতে 0b prefix থাকে, তাই আমরা [2:] দিয়ে সেটা কেটে ফেলেছি।

📌 এক কথায় সারাংশ:
"দশমিক সংখ্যাকে ২ দিয়ে ভাগ করতে করতে ভাগশেষগুলো উল্টো করে সাজালেই বাইনারি সংখ্যা পাওয়া যায়।"

🔜 এরপর যদি প্রস্তুত থাকো, আমি 7️⃣ Number Guessing Game দিয়ে শুরু করতে পারি (যেখানে Random + Loop ব্যবহার করব)।
তুমি বললেই আমি শুরু করি!

You said:
ok
ChatGPT said:
তাহলে চল এবার করি:

🎯 7️⃣ Number Guessing Game
লজিক: Random + Loop
বর্ণনা:
কম্পিউটার একটি র‌্যান্ডম সংখ্যা বেছে নেবে (ধরা যাক 1 থেকে 100 এর মধ্যে), আর ইউজারকে সেটি অনুমান করতে হবে। যতক্ষণ পর্যন্ত ইউজার সঠিক সংখ্যা না বলে, ততক্ষণ সে অনুমান করতে থাকবে। প্রতিবার জানানো হবে—তোমার অনুমান বড় না ছোট।

✅ Python কোড:
import random  # র‍্যান্ডম সংখ্যা তৈরি করতে

# কম্পিউটার 1 থেকে 100 এর মধ্যে একটি সংখ্যা বেছে নেয়
secret_number = random.randint(1, 100)

# গেস করা সংখ্যা
guess = None
tries = 0  # কয়বার চেষ্টা করেছে

print("আমি ১ থেকে ১০০ এর মধ্যে একটি সংখ্যা ভেবেছি। তোমার কাজ সেটি খুঁজে বের করা!")

# যতক্ষণ না সঠিক সংখ্যা ধরে
while guess != secret_number:
    guess = int(input("তোমার অনুমান: "))
    tries += 1

    if guess < secret_number:
        print("📉 খুব ছোট! আবার চেষ্টা করো।")
    elif guess > secret_number:
        print("📈 খুব বড়! আবার চেষ্টা করো।")
    else:
        print(f"🎉 সঠিক! তুমি {tries} বার চেষ্টা করেছিলে।")
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
import random	র‌্যান্ডম সংখ্যা তৈরির জন্য Python মডিউল
secret_number = random.randint(1, 100)	কম্পিউটার ১ থেকে ১০০ এর মধ্যে একটি গোপন সংখ্যা নেয়
guess = None	ইউজারের গেস শুরুতে কিছু না
tries = 0	গেস সংখ্যা গণনার জন্য
while guess != secret_number:	যতক্ষণ না ইউজার সঠিক সংখ্যা বলে
guess = int(input(...))	ইউজারের অনুমান নিই
tries += 1	প্রতিবার গেস করলে একবার করে বাড়ে
if guess < secret_number:	যদি ইউজারের গেস ছোট হয়
elif guess > secret_number:	যদি ইউজারের গেস বড় হয়
else:	যদি ইউজার ঠিক বলে
print(...)	মেসেজ দেখাই
📝 উদাহরণ ইনপুট-আউটপুট (ধরি secret_number = 45):
তোমার অনুমান: 30  
📉 খুব ছোট! আবার চেষ্টা করো।

তোমার অনুমান: 50  
📈 খুব বড়! আবার চেষ্টা করো।

তোমার অনুমান: 45  
🎉 সঠিক! তুমি 3 বার চেষ্টা করেছিলে।
📌 এক কথায় সারাংশ:
"কম্পিউটার একটি সংখ্যা বেছে নেয়, ইউজার সেটি অনুমান করে যতক্ষণ না মিলে যায়।"

🔜 এরপর আমি তৈরি 8️⃣ Basic Calculator App (Function + Input) নিয়ে কাজ করতে।
বললেই শুরু করি!

You said:
ok
ChatGPT said:
তাহলে চল এবার করি:

🧮 8️⃣ Basic Calculator App
লজিক: Function + Input
বর্ণনা:
এই অ্যাপে ইউজার দুটি সংখ্যা ইনপুট দেবে এবং একটি অপারেশন (যোগ, বিয়োগ, গুণ, ভাগ) বেছে নেবে। তারপর সেই অনুযায়ী ফলাফল দেখাবে।

✅ Python কোড:
# প্রতিটি অপারেশনের জন্য আলাদা ফাংশন তৈরি করি
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "❌ ০ দিয়ে ভাগ করা যায় না!"
    return x / y

# ইউজারের কাছ থেকে ইনপুট নিই
print("নিচের অপশনগুলো থেকে একটি বেছে নাও:")
print("1. যোগ (+)")
print("2. বিয়োগ (-)")
print("3. গুণ (*)")
print("4. ভাগ (/)")

choice = input("তোমার অপশন (1/2/3/4): ")

num1 = float(input("প্রথম সংখ্যা দাও: "))
num2 = float(input("দ্বিতীয় সংখ্যা দাও: "))

# অপশন অনুযায়ী কাজ করি
if choice == '1':
    print("ফলাফল:", add(num1, num2))
elif choice == '2':
    print("ফলাফল:", subtract(num1, num2))
elif choice == '3':
    print("ফলাফল:", multiply(num1, num2))
elif choice == '4':
    print("ফলাফল:", divide(num1, num2))
else:
    print("❌ ভুল অপশন বেছে নিয়েছো!")
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
def add(x, y):	যোগের জন্য ফাংশন
def subtract(x, y):	বিয়োগের জন্য ফাংশন
def multiply(x, y):	গুণের জন্য ফাংশন
def divide(x, y):	ভাগের জন্য ফাংশন, ০ দিয়ে ভাগের চেকসহ
choice = input(...)	ইউজার কোন অপারেশন করতে চায় সেটা নেয়
num1, num2 = float(input(...))	দুটি ইনপুট নেই (দশমিক সাপোর্টসহ)
if...elif...else	অপারেশন অনুযায়ী সঠিক ফাংশন কল করি
📝 উদাহরণ ইনপুট-আউটপুট:
তোমার অপশন (1/2/3/4): 1  
প্রথম সংখ্যা দাও: 12  
দ্বিতীয় সংখ্যা দাও: 8  
ফলাফল: 20.0
📌 এক কথায় সারাংশ:
"ইউজার যে অপারেশন চায়, সেই অনুযায়ী দুটি সংখ্যার উপর ফাংশন চালিয়ে ফলাফল দেখানো হয়।"

🔜 এবার চল করি 9️⃣ To-Do List App (File Handling) — যেখানে ইউজার কাজ লিখবে, ফাইলে সংরক্ষণ করবে এবং চাইলে আগের কাজগুলো দেখতেও পারবে।

তুমি বললেই আমি লিখে দিচ্ছি। Ready? 😊

You said:
ok
ChatGPT said:
চল, এবার করলাম:

📝 9️⃣ To-Do List App (Using File Handling)
লজিক: File Read/Write + Input
বর্ণনা:
এই অ্যাপে ইউজার কাজগুলো লিস্টে যোগ করতে পারবে, ফাইলে সেভ হবে। আবার চাইলে কাজগুলো দেখতে পারবে।

✅ Python কোড:
# ফাইলের নাম
filename = "todo_list.txt"

# মেনু দেখাই
print("📋 To-Do List App")
print("1. কাজ যোগ করো")
print("2. সব কাজ দেখো")

choice = input("তোমার অপশন (1/2): ")

# কাজ যোগ করবো
if choice == "1":
    task = input("তোমার কাজ লিখো: ")
    with open(filename, "a") as file:  # 'a' = append mode
        file.write(task + "\n")
    print("✅ কাজ যোগ হয়েছে!")

# সব কাজ দেখবো
elif choice == "2":
    try:
        with open(filename, "r") as file:
            tasks = file.readlines()
            print("\n📌 তোমার কাজগুলো:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("❌ এখনো কোনো কাজ নেই!")
else:
    print("❌ ভুল অপশন বেছেছো!")
📘 প্রতিটি লাইনের ব্যাখ্যা (সহজ বাংলায়):
লাইন	ব্যাখ্যা
filename = "todo_list.txt"	কাজ সংরক্ষণের জন্য একটি টেক্সট ফাইল
if choice == "1":	যদি কাজ যোগ করতে চায়
with open(..., "a")	ফাইল ওপেন করি অ্যাপেন্ড (শেষে যোগ) মোডে
file.write(...)	ফাইলে কাজ লিখি
elif choice == "2":	যদি কাজ দেখতে চায়
file.readlines()	ফাইল থেকে সব লাইন পড়ে নিই
enumerate(...)	প্রতিটি কাজ নাম্বারসহ দেখাই
try/except	ফাইল না থাকলে ভুল বার্তা দেখাই
📝 উদাহরণ ইনপুট-আউটপুট:
📋 To-Do List App  
1. কাজ যোগ করো  
2. সব কাজ দেখো  
তোমার অপশন (1/2): 1  
তোমার কাজ লিখো: গণিতের হোমওয়ার্ক  
✅ কাজ যোগ হয়েছে!
📌 এক কথায় সারাংশ:
"ইউজার কাজ লিখে টেক্সট ফাইলে সেভ করে, আবার পরে সব কাজ পড়েও দেখতে পারে।"

🔜 এখন বাকি আছে শেষ সমস্যা — 🔟 Login System (Input + Condition + File)
তুমি প্রস্তুত থাকলে, বলো — আমি শুরু করি! ✅

You said:
ok
ChatGPT said:
চল, এবার শেষ সমস্যাটি করি:

🔐 🔟 Login System (Input + Condition + File Handling)
লজিক: Input + Condition + File Handling
বর্ণনা:
এই সিস্টেমে ইউজার রেজিস্টার (নতুন অ্যাকাউন্ট তৈরি) করতে পারবে এবং পরে লগইন করতে পারবে। ইউজারনেম-পাসওয়ার্ড ফাইলে সেভ হবে।

✅ Python কোড:
# ফাইল যেখানে ইউজারের তথ্য সংরক্ষিত থাকবে
filename = "users.txt"

# মেনু দেখাই
print("🔐 Login System")
print("1. রেজিস্টার করো")
print("2. লগইন করো")

choice = input("তোমার অপশন (1/2): ")

# রেজিস্টার করার জন্য
if choice == "1":
    username = input("নতুন ইউজারনেম দিন: ")
    password = input("পাসওয়ার্ড দিন: ")
    
    # ফাইলে তথ্য লিখি
    with open(filename, "a") as file:
        file.write(username + "," + password + "\n")
    print("✅ রেজিস্ট্রেশন সফল!")

# লগইন করার জন্য
elif choice == "2":
    username = input("ইউজারনেম লিখো: ")
    password = input("পাসওয়ার্ড লিখো: ")
    
    found = False
    try:
        with open(filename, "r") as file:
            users = file.readlines()
            for user in users:
                saved_user, saved_pass = user.strip().split(",")
                if saved_user == username and saved_pass == password:
                    found = True
                    break

        if found:
            print("🎉 লগইন সফল! স্বাগতম,", username)
        else:
            print("❌ ভুল ইউজারনেম বা পাসওয়ার্ড!")
    except FileNotFoundError:
        print("❌ এখনো কোনো ইউজার রেজিস্টার করেনি!")

else:
    print("❌ ভুল অপশন বেছেছো!")
📘 প্রতিটি লাইনের সহজ ব্যাখ্যা (বাংলায়):
লাইন	ব্যাখ্যা
filename = "users.txt"	ইউজারনেম-পাসওয়ার্ড রাখার ফাইল
choice = input(...)	ইউজার কী করতে চায় (রেজিস্টার/লগইন)
with open(filename, "a")	রেজিস্টার করলে ফাইলে তথ্য যোগ করি
file.write(...)	ইউজারনেম, পাসওয়ার্ড কমা দিয়ে সংরক্ষণ
with open(filename, "r")	লগইনের সময় ফাইল থেকে তথ্য পড়ি
strip().split(",")	প্রতিটি লাইন থেকে ইউজারনেম ও পাসওয়ার্ড আলাদা করি
if saved_user == username and saved_pass == password:	মিল থাকলে লগইন সফল
FileNotFoundError	ফাইল না থাকলে সুন্দর বার্তা দেখাই
📝 উদাহরণ ইনপুট-আউটপুট:
🔐 Login System  
1. রেজিস্টার করো  
2. লগইন করো  
তোমার অপশন (1/2): 1  
নতুন ইউজারনেম দিন: rakib  
পাসওয়ার্ড দিন: 1234  
✅ রেজিস্ট্রেশন সফল!
তোমার অপশন (1/2): 2  
ইউজারনেম লিখো: rakib  
পাসওয়ার্ড লিখো: 1234  
🎉 লগইন সফল! স্বাগতম, rakib
📌 এক কথায় সারাংশ:
"রেজিস্টার করলে ইউজারের তথ্য ফাইলে সেভ হয়, আর লগইনের সময় মিলিয়ে চেক করা হয়।"

✅ তুমি এখন পুরো ১০টি প্রজেক্টের কোড + লজিক + ব্যাখ্যা শেষ করে ফেলেছো!
📁 চাইলে আমি এগুলোকে একসাথে একটি .zip ফাইল বা .py ফরম্যাটে সাজিয়ে দিতে পারি।

বললে করে দিই, অথবা বলো — আর কী সাহায্য করতে পারি? 😊




Attach

Search

Study

Voice
No file chosenNo file chosen
ChatGPT can make mistakes. Check important info.
