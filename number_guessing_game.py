#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Number Guessing Game (Bangla Version)
লেখক: ChatGPT
চালানোর উপায়: python number_guessing_game.py
"""

import random
import sys
from datetime import datetime

BANNER = r"""
=========================================
     🎲 Number Guessing Game (Bangla) 🎯
=========================================
"""

def ask_int(prompt, min_val=None, max_val=None):
    """Safely ask for an integer with optional bounds."""
    while True:
        try:
            val = int(input(prompt))
            if min_val is not None and val < min_val:
                print(f"⚠️  কমপক্ষে {min_val} দিন!")
                continue
            if max_val is not None and val > max_val:
                print(f"⚠️  সর্বোচ্চ {max_val} পর্যন্ত দিন!")
                continue
            return val
        except ValueError:
            print("❌ সংখ্যা লিখুন (integer).")

def choose_range():
    print("\nসংখ্যার পরিসর বাছাই করুন:")
    print("1) 1 থেকে 50")
    print("2) 1 থেকে 100 (ডিফল্ট)")
    print("3) কাস্টম পরিসর")
    choice = input("পছন্দ (1/2/3): ").strip()
    if choice == "1":
        return 1, 50
    elif choice == "3":
        low = ask_int("শুরু (যেমন 1): ")
        high = ask_int("শেষ (যেমন 100): ", min_val=low+1)
        return low, high
    else:
        return 1, 100

def choose_difficulty():
    print("\nডিফিকাল্টি বাছাই করুন:")
    print("1) Easy (চেষ্টা: 10)")
    print("2) Normal (চেষ্টা: 7)")
    print("3) Hard (চেষ্টা: 5)")
    choice = input("পছন্দ (1/2/3): ").strip()
    if choice == "1":
        return 10
    elif choice == "3":
        return 5
    else:
        return 7

def play_round():
    print(BANNER)
    low, high = choose_range()
    attempts = choose_difficulty()

    secret = random.randint(low, high)
    used = 0

    print(f"\nআমি {low} থেকে {high} এর মধ্যে একটি সংখ্যা ভেবেছি।")
    print(f"আপনার মোট চেষ্টা: {attempts}। শুভকামনা! ✨\n")

    while used < attempts:
        guess = ask_int(f"[চেষ্টা {used+1}/{attempts}] আপনার অনুমান: ", min_val=low, max_val=high)
        used += 1

        if guess == secret:
            print(f"✅ দারুণ! সঠিক উত্তর: {secret}")
            score = max(0, (attempts - used + 1))  # বেশি বাকি থাকলে স্কোর বেশি
            print(f"⭐ স্কোর: {score}")
            return True, score, used, (low, high)
        elif guess < secret:
            print("🔼 আরও বড় সংখ্যা ভাবুন!")
        else:
            print("🔽 আরও ছোট সংখ্যা ভাবুন!")

        if used < attempts:
            diff = abs(secret - guess)
            if diff == 0:
                hint = ""
            elif diff <= (high - low) * 0.05:
                hint = "খুব কাছাকাছি! 🔥"
            elif diff <= (high - low) * 0.15:
                hint = "কাছাকাছি। 🙂"
            else:
                hint = "দূরে আছেন। 🤔"
            print(f"ইঙ্গিত: {hint}\n")

    print(f"\n⌛ চেষ্টা শেষ! সঠিক সংখ্যা ছিল: {secret}")
    return False, 0, used, (low, high)

def main():
    print(BANNER)
    name = input("আপনার নাম (ইচ্ছামত): ").strip() or "Guest"

    total_rounds = 0
    total_score = 0

    while True:
        won, score, used, rg = play_round()
        total_rounds += 1
        total_score += score

        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n📄 সারাংশ: {'জিতেছেন' if won else 'হারিয়েছেন'} | স্কোর +{score} | চেষ্টা {used} | সময় {stamp}")
        print(f"মোট রাউন্ড: {total_rounds} | মোট স্কোর: {total_score}")

        again = input("\nআবার খেলবেন? (y/n): ").strip().lower()
        if again != 'y':
            break

    print(f"\nধন্যবাদ, {name}! খেলা শেষ। আপনার মোট স্কোর: {total_score} 🎉")
    print("বিদায়! 👋")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ খেলা বন্ধ করা হয়েছে। দেখা হবে আবার!")
        sys.exit(0)
