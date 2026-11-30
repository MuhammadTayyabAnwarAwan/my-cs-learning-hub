# OOP 05 · Inheritance

1. **Simple explanation:** A class reuses and extends another class.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** An ElectricCar is a Car with a battery.

## 5. Code: Python
```python
class Car:
    def drive(self):
        return "driving"

class ElectricCar(Car):
    def charge(self):
        return "charging"
```

## 5. Code: C# (.NET)
```csharp
class Car { public string Drive() => "driving"; }
class ElectricCar : Car { public string Charge() => "charging"; }
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **inheritance**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain inheritance with an example from one of your own projects.
-
