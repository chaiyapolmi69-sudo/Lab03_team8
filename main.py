"""รันตัวอย่างการใช้งานทั้ง 4 โมดูล: python main.py"""
from counter import count_words
from reverser import reverse_words
from cleaner import clean_text
from caser import capitalize_words

print("count_words:", count_words("a b c"))
print("reverse_words:", reverse_words("hello first year"))
print("clean_text:", clean_text(" hello world "))
print("capitalize_words:", capitalize_words("hello first year"))
