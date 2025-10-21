try:
    x = 10 / 2
     
except ZeroDivisionError:
    print("math error")
    
    
✅ সাধারণভাবে ব্যবহৃত Python Error / Exception গুলো:
Exception Name	কখন হয় (বাংলায় ব্যাখ্যা)
ZeroDivisionError	০ দিয়ে ভাগ করলে
ValueError	ভুল টাইপের ভ্যালু (যেমন: int("abc"))
TypeError	ভুল টাইপ নিয়ে অপারেশন (যেমন: 2 + "3")
NameError	ভ্যারিয়েবলের নাম খুঁজে না পেলে
IndexError	লিস্টে নেই এমন ইনডেক্স অ্যাক্সেস করলে
KeyError	ডিকশনারিতে নেই এমন কী খুঁজলে
FileNotFoundError	ফাইল খুঁজে না পেলে
IOError / OSError	ফাইল/ইনপুট-আউটপুট সংক্রান্ত সমস্যা হলে
AttributeError	কোন অবজেক্টে নেই এমন attribute অ্যাক্সেস করলে
ImportError	কোন মডিউল ইমপোর্ট করতে না পারলে
RuntimeError	রানটাইম-এ সাধারণ ভুল
IndentationError	সঠিকভাবে ইন্ডেন্ট না দিলে
SyntaxError	কোডের সিনট্যাক্স ভুল হলে
MemoryError	যখন মেমোরি শেষ হয়ে যায়
StopIteration	লুপ শেষ হয়ে গেলে (iterator/loop end)
Exception	সব ধরনের error এর parent class (সাধারণ exception ধরতে ব্যবহৃত হয়)