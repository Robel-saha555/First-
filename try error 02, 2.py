try:
    # Take input from the user and convert it to an integer
    num = int(input("Enter a number: "))

    # Divide 10 by the user input
    result = 10 / num

    # If no exception occurs, print the result
    print("Result:", result)

except ZeroDivisionError:
    # This block runs if the user enters 0 (division by zero is not allowed)
    print("Math error: Cannot divide by zero.")

except ValueError:
    # This block runs if the input is not a valid integer (like letters or symbols)
    print("Give a valid number.")

else:
    # This block runs if no exceptions occur in the try block
    print("Divisional result printed successfully.")

finally:
    # This block always runs, no matter what (error or not)
    print("This block is always executed.")


🧠 প্রতিটি অংশের বাংলা ব্যাখ্যা:
অংশ	ব্যাখ্যা (বাংলায়)
try	এখানে এমন কোড থাকে যেগুলোতে ভুল (error) হওয়ার সম্ভাবনা থাকে
except ZeroDivisionError	যদি 0 দিয়ে ভাগ করার চেষ্টা হয়, তখন এই অংশ চলবে
except ValueError	যদি ইউজার ভুল ইনপুট (যেমন: সংখ্যা না দিয়ে অক্ষর) দেয়
else	যদি try ব্লকে কোন exception না হয়, তাহলে এই অংশ চলবে
finally	এই অংশ সবশেষে সবসময়ই চলে, যাই হোক না কেন