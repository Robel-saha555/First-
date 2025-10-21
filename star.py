#	Even or Odd checker	Condition (if-else)

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
    

# write a program to cheak the weather a number is positive, negative or Zero. 

num = float(input("enter a num: "))

if num > 0:
    print("positive number")
    
elif num < 0:
    print("negative number")
    
else:
    print("Zero")
    
    
#✅ Find the Biggest of 3 Numbers – Using nested if (Beginner Level)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b:
    if a >= c:
        print(f"The biggest number is {a}")
    else:
        print(f"The biggest number is {c}")
else:
    if b >= c:
        print(f"The biggest number is {b}")
    else:
        print(f"The biggest number is {c}")

🔍 ব্যাখ্যা (বাংলায়):

ইউজার থেকে ৩টি সংখ্যা নেওয়া হয়েছে: a, b, c।

প্রথমে চেক করা হচ্ছে a >= b কিনা:

যদি হয়, তাহলে আবার চেক করছে a >= c কিনা:

যদি সত্যি হয় → a-ই সবচেয়ে বড়।

না হলে → c সবচেয়ে বড়।

আর যদি a >= b না হয়, তাহলে:

চেক করছে b >= c কিনা:

যদি হয় → b সবচেয়ে বড়।

না হলে → c সবচেয়ে বড়।

🧠 নোট:

এখানে আমরা >= ব্যবহার করেছি যাতে দুইটা সংখ্যা সমান হলেও ঠিকভাবে কাজ করে।

এটি শুধুমাত্র if এবং nested if দিয়েই করা হয়েছে – কোন elif বা max() ফাংশন ব্যবহার করা হয়নি।


❌ সাধারণভাবে (পুরাতন পদ্ধতি):
name = "Rahim"
print("Hello " + name + ", welcome!")


এখানে + দিয়ে স্ট্রিং যোগ করতে হয়েছে — একটু ঝামেলা হয়।

✅ f-string দিয়ে:
name = "Rahim"
print(f"Hello {name}, welcome!")

🔄 ফলাফল:
Hello Rahim, welcome!

🔹 কেন f ব্যবহার করবো?
কারণ	ব্যাখ্যা
✅ সহজ ও পরিষ্কার কোড	ভেরিয়েবল স্ট্রিংয়ের মধ্যে সরাসরি বসানো যায়
✅ দ্রুত লেখা যায়	বেশি + বা format() লেখার দরকার হয় না
✅ এক্সপ্রেশন বসানো যায়	শুধু ভেরিয়েবল না, হিসাবও করা যায়
🧠 উদাহরণ: এক্সপ্রেশন সহ
a = 5
b = 3
print(f"{a} + {b} = {a + b}")


➡️ আউটপুট:

5 + 3 = 8

✅ সংক্ষিপ্তভাবে মনে খো:

f"Text {variable}" → এর মানে: স্ট্রিং এর মধ্যে ভেরিয়েবল/হিসাব বসাও



#আমরা এখানে তৃতীয় একটি ভেরিয়েবল ব্যবহার করে swapping করব।

a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

       # Swapping using a temporary variable
temp = a
a = b
b = temp

print(f"After swapping: a = {a}, b = {b}")

🔍 ব্যাখ্যা (বাংলায়):
ধাপ	কী হচ্ছে
temp = a	প্রথমে a এর মান temp নামে একটি অস্থায়ী ভেরিয়েবলে রাখা হচ্ছে।
a = b	এখন b এর মান a তে বসানো হচ্ছে।
b = temp	অবশেষে temp (মানে পুরানো a) রাখা হচ্ছে b তে।
🧪 উদাহরণ:

ইনপুট:

a = 10
b = 20


আউটপুট:

After swapping: a = 20, b = 10



#✅ Sum of First N Numbers – Using Loop (Beginner Level)
🔹 Python Code (Using for loop):
    
n = int(input("Enter a number (N): "))

total = 0

for i in range(1, n + 1):
    total = total + i

print(f"Sum of first {n} numbers is: {total}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	ব্যাখ্যা
n	ইউজারের দেওয়া সংখ্যা, যতদূর পর্যন্ত যোগ হবে
total = 0	শুরুতে যোগফলের ভেরিয়েবল, মান ০
for i in range(1, n + 1)	১ থেকে n পর্যন্ত লুপ চালাবে
total = total + i	প্রতিবার i যোগ হচ্ছে total-এ
শেষে print	মোট যোগফল দেখায়
🧪 উদাহরণ:

Input:
n = 5
Output:

Sum of first 5 numbers is: 15
(কারণ: 1 + 2 + 3 + 4 + 5 = 15)

🔁 Bonus: Using while loop
n = int(input("Enter a number (N): "))
total = 0
i = 1

while i <= n:
    total = total + i
    i = i + 1

print(f"Sum of first {n} numbers is: {total}")

✅ চাইলে আরও শেখাতে পারি:

🔢 শুধুমাত্র even/odd সংখ্যার sum

🧠 formula দিয়ে (n*(n+1)//2) করে sum

🧮 recursion দিয়ে sum



#🔁 Recursion ব্যবহার করে (Intermediate Concept)

উদাহরণ:

5
!
=
5
×
4
×
3
×
2
×
1
=
120
5!=5×4×3×2×1=120

✅ 1. Factorial Using Loop (for loop)
n = int(input("Enter a number: "))

factorial = 1

for i in range(1, n + 1):
    factorial = factorial * i

print(f"Factorial of {n} is: {factorial}")

🔍 ব্যাখ্যা (বাংলায়):

ইউজারের কাছ থেকে একটি সংখ্যা নিচ্ছে।

factorial = 1 → শুরুতে মান ১ দিয়ে শুরু করছি।

for i in range(1, n+1) → ১ থেকে n পর্যন্ত লুপ।

factorial = factorial * i → প্রতিবার গুণ হচ্ছে।

শেষে ফলাফল প্রিন্ট।

🧪 উদাহরণ:
Input:

n = 5

Output:
Factorial of 5 is: 120

🔁 2. Factorial Using Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
result = factorial(num)
print(f"Factorial of {num} is: {result}")

🔍 ব্যাখ্যা (বাংলায়):

Recursion মানে একটি ফাংশন নিজেকেই কল করে।

factorial(n) → যদি n 0 বা 1 হয়, তাহলে 1 রিটার্ন করে (base case)।

না হলে → n * factorial(n-1) (Recursive call)

⚠️ Extra Notes:

Factorial শুধু non-negative integers (0, 1, 2, 3...) এর জন্য করা হয়।

Python-এ খুব বড় সংখ্যা দিলে recursion এ RecursionError হতে পারে।


💡 While loop দিয়ে factorial
🧪 Input validation (negative দিলে error দেখানো)

🧠 Memoization সহ recursive factorial (Advanced)



#চল আমরা শিখি Multiplication Table (গুণের নামতা) কীভাবে loop ব্যবহার করে বানাতে হয় — একদম beginner-friendlyভাবে।

✅ Multiplication Table using for loop

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
n = int(input(...))	ইউজার থেকে সংখ্যা ইনপুট নিচ্ছে যার নামতা বানাবো
for i in range(1, 11)	১ থেকে ১০ পর্যন্ত লুপ চালাচ্ছে
print(f"{n} x {i} = {n * i}")	প্রতিটি ধাপে নামতা প্রিন্ট করছে
🧪 উদাহরণ:

Input:

n = 5
Output:

5 x 1 = 5  
5 x 2 = 10  
5 x 3 = 15  
5 x 4 = 20  
...  
5 x 10 = 50

🔁 Bonus: Table using while loop
n = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1

✅ চাইলে আরও শিখতে পারো:

🔢 একসাথে একাধিক সংখ্যার নামতা

📄 নামতা ফাইলে সংরক্ষণ (write to file)

🎨 নামতা টেবিল ফর্মে সাজানো

বললেই দিয়ে দেবো! 😊

You said:
Count number of digits	Math logic
ChatGPT said:
    
    

#চল এখন শিখি কীভাবে Math logic ব্যবহার করে একটি সংখ্যায় কতটি digit আছে (সংখ্যার অঙ্ক গুনে) তা বের করা যায় — একদম beginner level থেকে।

✅ Count Number of Digits – Using Math Logic (Without converting to string)

n = int(input("Enter a number: "))

# Handle negative numbers
n = abs(n)

count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        n = n // 10
        count += 1

print(f"Total number of digits: {count}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
abs(n)	যদি ইনপুট নেগেটিভ হয়, তাহলে পজিটিভ করে নেয়
count = 0	digit গোনার জন্য কাউন্টার
n == 0	0 এর জন্য আলাদা করে 1 গুনে নেয় (কারণ 0 এরও 1 digit আছে)
while n > 0	যতক্ষণ n 0 না হয়
n = n // 10	প্রতিবার সংখ্যা ১০ দিয়ে ভাগ করলে এক অঙ্ক কমে
count += 1	প্রতি ধাপে ১ করে digit গোনা হয়
🧪 উদাহরণ:
Input:

n = 4567
Output:

Total number of digits: 4
(কারণ: 4, 5, 6, 7 → মোট ৪টি digit)

🔁 Bonus: অন্যভাবে (string method – সহজ কিন্তু Math logic না)
n = input("Enter a number: ")
n = n.lstrip('-')  # Negative হলে - বাদ দিচ্ছে
print(f"Total number of digits: {len(n)}")

✅ চাইলে আরও শিখতে পারো:

🔁 Float বা decimal এর digit গোনা

📄 সংখ্যা লিখে digit count করা (file থেকে)

🧮 Recursive function দিয়ে digit count

বললেই দিয়ে দিচ্ছি! 😊

You said:
Reverse a number	Math logic
ChatGPT said:

#চল, এখন শিখি কীভাবে Math logic ব্যবহার করে (string ছাড়া) একটি সংখ্যা উল্টে (reverse) করা যায়।

✅ Reverse a Number – Using Math Logic (Without converting to string)

n = int(input("Enter a number: "))

# Handle negative numbers
negative = False
if n < 0:
    negative = True
    n = abs(n)

reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if negative:
    reverse = -reverse

print(f"Reversed number: {reverse}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
n % 10	শেষ digit বের করে
reverse * 10 + digit	আগের reverse মানকে ১০ গুণ করে নতুন digit যোগ করা হয়
n = n // 10	মূল সংখ্যার শেষ digit বাদ দেওয়া হয়
negative	যদি ইনপুট নেগেটিভ হয়, শেষে - চিহ্ন যোগ করা হয়
🧪 উদাহরণ:
Input:
n = 1234

Output:
Reversed number: 4321


Input:
n = -120

Output:
Reversed number: -21

শেষে থাকা ০ বাদ পড়ে, কারণ গাণিতিকভাবে 021 বলে কিছু নেই)

✅ চাইলে আরও শিখতে পারো:

🔁 Palindrome check (উল্টে দিলেও যদি একই থাকে)

🔢 Float (ভগ্নাংশ) সংখ্যার reverse

🧠 Recursion দিয়ে reverse করা

বললেই দিয়ে দিই! 😊



#চল খুব সহজভাবে শিখি কীভাবে Palindrome Number চেক করতে হয় — দুইভাবে:

✅ String Logic দিয়ে (সহজ)

🧠 Math Logic দিয়ে (গণিতভিত্তিক, বেসিক লজিক)

🧠 প্রথমে বুঝে নিই: Palindrome Number কী?

Palindrome হলো এমন সংখ্যা যা উল্টে দিলেও আগের মতোই থাকে।

উদাহরণ:

✅ 121 → উল্টেও 121 → Palindrome

❌ 123 → উল্টে 321 → Not Palindrome

✅ 1. Palindrome Check – Using String Logic
n = input("Enter a number: ")

# Negative number can't be palindrome (in most cases)
if n == n[::-1]:
    print("Palindrome Number")
else:
    print("Not a Palindrome")

🔍 ব্যাখ্যা:

n[::-1] → স্ট্রিং উল্টে দেয়

যদি n আর n[::-1] সমান হয় → Palindrome

🧠 2. Palindrome Check – Using Math Logic (Without converting to string)
num = int(input("Enter a number: "))

original = num
reverse = 0

# Handle negative number
if num < 0:
    print("Not a Palindrome")
else:
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    if original == reverse:
        print("Palindrome Number")
    else:
        print("Not a Palindrome")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
digit = num % 10	শেষ অঙ্ক বের করে
reverse = reverse * 10 + digit	উল্টানো সংখ্যা তৈরি
শেষে তুলনা → original == reverse	যদি সমান হয় → Palindrome
🧪 উদাহরণ:
Input	Output
121	Palindrome
12321	Palindrome
123	Not Palindrome
-121	Not Palindrome (negatives usually not considered)
✅ চাইলে আরও শিখতে পারো:

🔁 Palindrome for strings

🧮 Recursion দিয়ে Palindrome check

🧠 Ignore spaces/case for string palindromes

বললেই করে দেবো! 😊

You said:
Reverse a string	String slicing
ChatGPT said:
    
    
           ##### level> 0.1 -- 1.5 <<
#চল, এখন আমরা শিখি কিভাবে string slicing ব্যবহার করে একটি স্ট্রিং (string) উল্টানো (reverse) যায় — সবচেয়ে সহজ এবং beginner-friendly পদ্ধতিতে।

✅ Reverse a String – Using String Slicing

text = input("Enter a string: ")

reversed_text = text[::-1]

print(f"Reversed string: {reversed_text}")

🔍 ব্যাখ্যা (বাংলায়):

text[::-1] → এই slicing এর অর্থ:

start:stop:step

এখানে step = -1 → মানে ডান দিক থেকে বাঁ দিকে যাবে, অর্থাৎ উল্টো করে দেবে।

🧪 উদাহরণ:
Input	Output
hello	olleh
madam	madam (Palindrome)
Python	nohtyP
✅ Bonus: Without Slicing (using loop)
text = input("Enter a string: ")

reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(f"Reversed string: {reversed_text}")

✅ চাইলে আরও শিখতে পারো:

🧠 Check if a string is a palindrome

🔁 Reverse each word individually

📄 Reverse string from a file input

You said:
Count vowels in a string	Loop + condition
ChatGPT said:
    

#চল শিখি কিভাবে একটি স্ট্রিং-এর মধ্যে কতটি vowel (স্বরবর্ণ) আছে তা loop + condition ব্যবহার করে বের করতে হয় — একদম beginner level থেকে।

✅ Count Vowels in a String – Using loop + if condition

text = input("Enter a string: ")

vowel_count = 0

for char in text:
    if char.lower() in 'aeiou':
        vowel_count += 1

print(f"Number of vowels: {vowel_count}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
text	ইউজার থেকে স্ট্রিং ইনপুট নিচ্ছে
for char in text	স্ট্রিং-এর প্রতিটি অক্ষরের ওপর লুপ চালাচ্ছে
char.lower()	অক্ষরটিকে ছোটহাতের (lowercase) বানাচ্ছে, যাতে বড় হাতের অক্ষরেও কাজ করে
in 'aeiou'	চেক করছে অক্ষরটি vowel কিনা
vowel_count += 1	যদি vowel হয়, তাহলে কাউন্ট ১ বাড়ায়
🧪 উদাহরণ:

Input:

Hello World
Output:

Number of vowels: 3
(কারণ: e, o, o → মোট ৩টি vowel)

🔁 চাইলে আরও শিখতে পারো:

🔡 Consonant count

📊 প্রতিটি vowel কতবার এসেছে (frequency count)

📁 ফাইলে vowel count করা


	#Remove spaces from string	Replace / logic

#চল শিখি কিভাবে একটি স্ট্রিং থেকে space (ফাঁকা জায়গা) মুছে ফেলা যায় — দুটো পদ্ধতিতে:

✅ replace() method দিয়ে (সহজ)

🧠 loop + logic দিয়ে (beginner-friendly লজিক)

✅ Method 1: Using replace() – সরাসরি স্পেস মুছে ফেলা
text = input("Enter a string: ")

no_space = text.replace(" ", "")

print(f"String without spaces: {no_space}")

🔍 ব্যাখ্যা:

replace(" ", "") → সব space কে খালি দিয়ে বদলে দেয়, ফলে সব স্পেস চলে যায়।

🧠 Method 2: Using Loop + Logic – character ধরে ধরে চেক করে
text = input("Enter a string: ")

no_space = ""

for char in text:
    if char != " ":
        no_space += char

print(f"String without spaces: {no_space}")

🔍 ব্যাখ্যা:

প্রতিটি অক্ষর চেক করছে:

যদি অক্ষরটি space না হয় → তাহলে no_space-এ যোগ করে।

ফলে সব স্পেস বাদ পড়ে যায়।

🧪 উদাহরণ:
Input:

I love Python

Output:
IlovePython

✅ Bonus Ideas:

🔠 শুধু leading/trailing spaces মুছতে চাইলে → text.strip()

🧹 সব whitespace (tab, newline, etc.) মুছতে চাইলে → regex ব্যবহার করা যায়

বললেই সেইভাবে করে দেব! 😊

You said:
Count words in sentence	split()
ChatGPT said:
    
    

#চল, শেখা যাক কীভাবে একটি বাক্যে (sentence) কতটি শব্দ (words) আছে সেটা বের করতে হয় split() method ব্যবহার করে — খুব সহজ ও জনপ্রিয় পদ্ধতি।

✅ Count Words in a Sentence – Using split()

sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = len(words)

print(f"Number of words: {word_count}")

🔍 ব্যাখ্যা (বাংলায়):
অংশ	কাজ
sentence.split()	ডিফল্টভাবে স্পেস দিয়ে স্ট্রিং ভাগ করে, ফলে সব শব্দের একটি লিস্ট (list) পাওয়া যায়
len(words)	লিস্টের দৈর্ঘ্য (মোট শব্দের সংখ্যা) বের করে
🧪 উদাহরণ:
Input:
Hello, how are you doing today?
Output:
Number of words: 6

✅ Bonus:

যদি কমা, পিরিয়ড বা অন্য পাংচুয়েশন বাদ দিতে চাও, তাহলে re (regex) ব্যবহার করতে পারো।

চাইলে empty string বা multiple spaces থাকলে কীভাবে হ্যান্ডেল করবেন, সেই বিষয়েও শিখতে পারো।

বললেই আমি আরও detail দিয়ে দিবো! 😊

You said:
Palindrome string checker	Logic matching
ChatGPT said:

চল, খুব সহজভাবে শিখি কিভাবে Palindrome string চেক করতে হয় — দুইটি সহজ পদ্ধতিতে:

✅ String reverse করে সরাসরি তুলনা

🧠 Logic দিয়ে character-by-character মিলিয়ে চেক



####✅ 1. Palindrome Check – Using String Reverse
text = input("Enter a string: ")

 ছোট হাতের করে তুলনা করলে case-insensitive হয়
if text.lower() == text[::-1].lower():
    print("Palindrome String")
else:
    print("Not a Palindrome")

🧠 2. Palindrome Check – Using Logic (Matching Characters)
text = input("Enter a string: ").lower()

is_palindrome = True
start = 0
end = len(text) - 1

while start < end:
    if text[start] != text[end]:
        is_palindrome = False
        break
    start += 1
    end -= 1

if is_palindrome:
    print("Palindrome String")
else:
    print("Not a Palindrome")

🔍 ব্যাখ্যা:

প্রথম পদ্ধতিতে সরাসরি স্ট্রিং উল্টে তার সাথে তুলনা করা হয়।

দ্বিতীয় পদ্ধতিতে স্ট্রিংয়ের শুরু এবং শেষ থেকে character-wise মিলিয়ে যাচাই করা হয়।

🧪 উদাহরণ:
Input	Output
Madam	Palindrome String
hello	Not a Palindrome
✅ চাইলে আরো শিখতে পারো:

স্পেস ও punctuation বাদ দিয়ে palindrome চেক

Recursion দিয়ে palindrome চেক

বললেই দিয়ে দিবো! 😊
    
    

#চল, খুব সহজে শেখা যাক কিভাবে Python এ string এর প্রথম অক্ষর বড় হাতের (capitalize) করা যায় — built-in string function ব্যবহার করে।

✅ Capitalize First Letter – Using capitalize() Method

text = input("Enter a string: ")

capitalized_text = text.capitalize()

print(f"Capitalized string: {capitalized_text}")

🔍 ব্যাখ্যা (বাংলায়):

capitalize() method:

স্ট্রিংয়ের প্রথম অক্ষরকে বড় হাতের বানায়

বাকিটা ছোট হাতের অক্ষরে রূপান্তর করে

🧪 উদাহরণ:
Input	Output
hello world	Hello world
PYTHON	Python
mADaM	Madam
✅ Bonus: শুধু প্রথম অক্ষর বড়, বাকিটা যেমন ছিল তেমন রাখার জন্য

text = input("Enter a string: ")

if text:
    capitalized_text = text[0].upper() + text[1:]
else:
    capitalized_text = ""

print(f"Capitalized string: {capitalized_text}")

✅ চাইলে আরও শিখতে পারো:

title() method (প্রত্যেকটি শব্দের প্রথম অক্ষর বড় করা)

সব অক্ষর বড় করার জন্য upper()

সব অক্ষর ছোট করার জন্য lower()

বললেই আরও বুঝিয়ে দিই! 😊

You said:
Find duplicate characters	Dictionary / loop
ChatGPT said:
    
    

#চল, শেখা যাক কীভাবে একটি স্ট্রিংয়ের duplicate characters বের করতে হয় — dictionary + loop ব্যবহার করে।

✅ Find Duplicate Characters – Using Dictionary and Loop

text = input("Enter a string: ")

char_count = {}

# Count frequency of each character
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

# Find duplicates
duplicates = {}

for char, count in char_count.items():
    if count > 1:
        duplicates[char] = count

if duplicates:
    print("Duplicate characters and their counts:")
    for char, count in duplicates.items():
        print(f"'{char}': {count} times")
else:
    print("No duplicate characters found.")

🔍 ব্যাখ্যা (বাংলায়):

char_count dict এ প্রতিটি অক্ষরের frequency (গণনা) রাখি।

প্রথম লুপে সব অক্ষর গুনে।

দ্বিতীয় লুপে যেগুলোর count > 1, সেগুলোকে duplicates হিসেবে আলাদা করি।

শেষে duplicates প্রিন্ট করি।

🧪 উদাহরণ:

Input:

programming


Output:

Duplicate characters and their counts:
'g': 2 times
'r': 2 times
'm': 2 times

✅ চাইলে আরও শিখতে পারো:

বড়/ছোট হাতের অক্ষর আলাদা না করে চেক করা (case-insensitive)

শুধু duplicate character গুলোর লিস্ট বা সংখ্যা ফেরত দেওয়া

ফাংশন আকারে করা

বললেই সাহায্য করি! 😊

You said:
	Compare two strings	Conditionals
ChatGPT said:
    
    

#চল, খুব সহজভাবে শেখা যাক কিভাবে দুইটি স্ট্রিংকে তুলনা করতে হয় if-else conditionals ব্যবহার করে।

✅ Compare Two Strings – Using Conditionals

string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if string1 == string2:
    print("Both strings are equal.")
else:
    print("Strings are not equal.")

🔍 ব্যাখ্যা (বাংলায়):

== অপারেটর দিয়ে চেক করি দুইটা স্ট্রিং একই কিনা।

যদি একই হয় → "Both strings are equal." প্রিন্ট হবে।

না হলে → "Strings are not equal." দেখাবে।

🧪 উদাহরণ:
Input 1	Input 2	Output
hello	hello	Both strings are equal.
Hello	hello	Strings are not equal.
✅ Bonus: Case-insensitive comparison
if string1.lower() == string2.lower():
    print("Both strings are equal (case-insensitive).")
else:
    print("Strings are not equal.")

✅ চাইলে আরও শিখতে পারো:

lexicographical comparison (alphabetical order)

string length comparison

substring check (in operator)

বললে বুঝিয়ে দিবো