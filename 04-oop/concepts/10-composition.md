# OOP 10 · Composition

1. **Simple explanation:** An object is built from other objects it owns (has-a).
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A Car has an Engine; the engine dies with the car.

## 5. Code: Python
```python
class Engine:
    def start(self): return "vroom"

class Car:
    def __init__(self):
        self.engine = Engine()   # Car owns its Engine
```

## 5. Code: C# (.NET)
```csharp
class Engine { public string Start() => "vroom"; }
class Car { private readonly Engine engine = new Engine(); }
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **composition**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain composition with an example from one of your own projects.
-
