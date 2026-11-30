# OOP 01 · Classes and Objects

1. **Simple explanation:** A class is a blueprint; an object is one thing built from it.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A Car class vs your actual car.

## 5. Code: Python
```python
class Car:
    def __init__(self, brand):
        self.brand = brand

my_car = Car("Toyota")
print(my_car.brand)
```

## 5. Code: C# (.NET)
```csharp
class Car {
    public string Brand;
    public Car(string brand) { Brand = brand; }
}
var myCar = new Car("Toyota");
Console.WriteLine(myCar.Brand);
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **classes and objects**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain classes and objects with an example from one of your own projects.
-
