def capitalize_words(text):
    """ทำให้ตัวอักษรแรกของแต่ละคำเป็นตัวพิมพ์ใหญ่

    ตัวอย่าง:
        capitalize_words("hello first year") -> "Hello First Year"
        capitalize_words("a  b")             -> "A B"
        capitalize_words("")                 -> ""
    """
    return " ".join(word.capitalize() for word in text.split())
