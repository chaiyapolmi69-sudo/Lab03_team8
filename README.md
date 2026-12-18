# Lab03_team8

## วัตถุประสงค์
ชุดฟังก์ชันช่วยจัดการข้อความ ทำเป็นทีม 4 คน สำหรับฝึก GitHub flow

## การติดตั้ง
ต้องใช้ Python 3.12 ขึ้นไป

```bash
git clone <URL ของ repository>
cd <ชื่อโฟลเดอร์>
```

## การใช้งาน

```bash
python main.py
```

## โมดูล

### counter.py (สมาชิก 1)
ฟังก์ชัน `count_words(text)` นับจำนวนคำในข้อความ เช่น `count_words("hello first year")` ได้ `3` และ `count_words("")` ได้ `0`

### reverser.py (สมาชิก 2)
ฟังก์ชัน `reverse_words(text)` กลับลำดับคำในข้อความ โดยยุบช่องว่างซ้ำให้เหลือช่องว่างเดียว เช่น `reverse_words("hello first year")` ได้ `year first hello`, `reverse_words("a b")` ได้ `b a` และข้อความว่างได้ข้อความว่าง

### cleaner.py (สมาชิก 3)
ฟังก์ชัน `clean_text(text)` ตัดช่องว่างหัวท้ายและยุบช่องว่างซ้ำให้เหลือช่องเดียว เช่น `clean_text(" hello world ")` ได้ `hello world` และ `clean_text("a  b ")` ได้ `a b`

### caser.py (สมาชิก 4)
ฟังก์ชัน `capitalize_words(text)` ทำให้ตัวอักษรแรกของแต่ละคำเป็นตัวพิมพ์ใหญ่ เช่น `capitalize_words("hello first year")` ได้ `Hello First Year` และ `capitalize_words("a  b")` ได้ `A B`

## ผู้จัดทำ

### สมาชิก 1
69114540062 Chaiyapol Mingkhwan (counter.py)

### สมาชิก 2
69114540668 Wichuda Sawutdee (reverser.py)

### สมาชิก 3
69114540152 Thanaphat Saenthaweesuk (cleaner.py)

### สมาชิก 4
69114540361 poomrapee43 (caser.py)
