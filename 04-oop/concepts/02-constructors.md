# OOP 02 · Constructors

1. **Simple explanation:** Special methods that set up a new object's starting state.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** Filling in a form when you open a bank account.

## 5. Code: Python
```python
class Student:
    def __init__(self, name, roll_no=0):
        self.name = name
        self.roll_no = roll_no
```

## 5. Code: C# (.NET)
```csharp
class Student {
    public string Name { get; }
    public int RollNo { get; }
    public Student(string name, int rollNo = 0) { Name = name; RollNo = rollNo; }
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **constructors**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain constructors with an example from one of your own projects.
-
