# OOP 07 · Method Overloading and Overriding

1. **Simple explanation:** Overloading: same name, different parameters (C#). Overriding: a subclass replaces a parent method.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A printer that prints text or images; a child class with its own version.

## 5. Code: Python
```python
# Python has no overloading: use default/optional arguments instead
class Animal:
    def sound(self): return "..."
class Dog(Animal):
    def sound(self): return "woof"   # overriding
```

## 5. Code: C# (.NET)
```csharp
class Printer {
    public void Print(string text) { }
    public void Print(byte[] image) { }   // overloading
}
class Animal { public virtual string Sound() => "..."; }
class Dog : Animal { public override string Sound() => "woof"; }   // overriding
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **method overloading and overriding**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain method overloading and overriding with an example from one of your own projects.
-
