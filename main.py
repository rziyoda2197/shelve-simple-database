import shelve

# Shelve bilan oddiy database yaratish
def create_shelve_database(filename):
    try:
        db = shelve.open(filename)
        return db
    except Exception as e:
        print(f"Error: {e}")

# Kalit-qiymatli ma'lumot saqlash
def save_data(db, key, value):
    db[key] = value
    db.sync()

# Kalit-qiymatli ma'lumot o'qish
def read_data(db, key):
    return db.get(key)

# Shelve database yopish
def close_shelve(db):
    db.close()

# Misol uchun ishlatish
if __name__ == "__main__":
    filename = "example.db"
    db = create_shelve_database(filename)
    
    save_data(db, "name", "John Doe")
    save_data(db, "age", 30)
    
    print(read_data(db, "name"))  # John Doe
    print(read_data(db, "age"))   # 30
    
    close_shelve(db)
```

Kodda quyidagi funksiyalar mavjud:

- `create_shelve_database`: Shelve bilan oddiy database yaratish uchun foydalaniladi.
- `save_data`: Kalit-qiymatli ma'lumot saqlash uchun foydalaniladi.
- `read_data`: Kalit-qiymatli ma'lumot o'qish uchun foydalaniladi.
- `close_shelve`: Shelve database yopish uchun foydalaniladi.

Misol uchun ishlatish uchun `if __name__ == "__main__":` qismida misol kod mavjud.
