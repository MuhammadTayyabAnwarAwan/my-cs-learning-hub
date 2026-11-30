# OOP 12 · Association

1. **Simple explanation:** A general link between two classes.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A Student and a Course.

## 5. Code: Python
```python
class Course: ...

class Student:
    def enroll(self, course):
        self.course = course   # a simple link
```

## 5. Code: C# (.NET)
```csharp
class Course { }
class Student { public Course? Course; public void Enroll(Course c) => Course = c; }
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **association**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain association with an example from one of your own projects.
-
