# 2026 AP Computer Science A — Complete Knowledge Outline

> **Applicable:** 2025–2026 School Year (May 2026 Exam)
> **Source:** College Board Official Course and Exam Description (CED), Revised Edition
> **Major Changes:** 10 units consolidated into 4; Inheritance & Polymorphism removed; File I/O added; MCQ increased to 42 questions

---

## Exam Overview

| Item | Details |
|------|---------|
| Section I | 42 Multiple-Choice Questions (MCQ), 90 minutes, 55% of total score |
| Section II | 4 Free-Response Questions (FRQ), 90 minutes, 45% of total score |
| Format | Digital exam (Bluebook platform) |
| Reference | Java Quick Reference Sheet provided during FRQ section |

### Four Units & Weights

| Unit | Name | Exam Weight |
|------|------|-------------|
| Unit 1 | Using Objects and Methods | 15%–25% |
| Unit 2 | Selection and Iteration | 25%–35% |
| Unit 3 | Class Creation | 10%–18% |
| Unit 4 | Data Collections | 30%–40% |

### Key Changes for 2026

- **Removed:** Inheritance, Polymorphism, Abstract Classes, Interfaces
- **Added:** File and Scanner classes for reading text files; dataset processing
- **Adjusted:** FRQ Q3 now tests ArrayList only (no longer arrays); MCQ increased from 40 to 42

---

## Unit 1: Using Objects and Methods

> Exam Weight: 15%–25%

### 1.1 Primitive Data Types

| Type | Size | Example | Default Value |
|------|------|---------|---------------|
| `int` | 32-bit | `int x = 42;` | 0 |
| `double` | 64-bit | `double pi = 3.14;` | 0.0 |
| `boolean` | — | `boolean flag = true;` | false |

**Core Knowledge Points:**

- Variable declaration and assignment: `int x = 5;`, `final int MAX = 100;` (constant)
- **Integer division truncation:** `7 / 2` evaluates to `3` (not 3.5!)
- **Modulo operator:** `17 % 5` evaluates to `2`
- **Type casting:**
  - Implicit widening: `int` → `double` automatically
  - Explicit narrowing: `(int) 3.9` evaluates to `3` (truncates, does NOT round)
  - Trap: `(double)(7 / 2)` = `3.0` (integer division first, then cast) vs `(double)7 / 2` = `3.5`
- **Arithmetic overflow:** `Integer.MAX_VALUE + 1` wraps to a negative number

### 1.2 The String Class

**Construction:**
- `String s = "Hello";` (string literal, stored in String pool)
- `String s = new String("Hello");` (heap object)

**Essential Methods:**

| Method | Return Type | Description | Example |
|--------|-------------|-------------|---------|
| `length()` | int | Length of the string | `"Hello".length()` → 5 |
| `substring(int from, int to)` | String | Substring [from, to) | `"Hello".substring(1, 4)` → "ell" |
| `substring(int from)` | String | From index to end | `"Hello".substring(2)` → "llo" |
| `indexOf(String str)` | int | First occurrence, -1 if not found | `"banana".indexOf("an")` → 1 |
| `indexOf(String str, int from)` | int | Search starting from index | `"banana".indexOf("an", 2)` → 3 |
| `equals(String other)` | boolean | Content comparison (case-sensitive) | `"Cat".equals("cat")` → false |
| `compareTo(String other)` | int | Lexicographic comparison | `"A".compareTo("B")` → negative |
| `charAt(int index)` | char | Character at given index | `"Hello".charAt(0)` → 'H' |

**Important Traps:**
- `==` compares references (addresses); `equals()` compares content
- Strings are **immutable** — any "modification" creates a new object
- `substring` excludes the end index (half-open interval)
- Indices start at 0; maximum index is `length() - 1`

### 1.3 The Math Class

All methods are `static` — call directly via the class name.

| Method | Return Type | Description | Example |
|--------|-------------|-------------|---------|
| `Math.abs(x)` | int/double | Absolute value | `Math.abs(-5)` → 5 |
| `Math.pow(base, exp)` | double | Exponentiation | `Math.pow(2, 3)` → 8.0 |
| `Math.sqrt(x)` | double | Square root | `Math.sqrt(16)` → 4.0 |
| `Math.random()` | double | Random in [0.0, 1.0) | Integer in [a, b]: `(int)(Math.random() * (b-a+1)) + a` |

### 1.4 Objects and References

- **Creating objects:** `ClassName obj = new ClassName(args);`
- **null reference:** An uninitialized object variable is null; calling a method on it throws `NullPointerException`
- **Reference assignment:** `obj2 = obj1;` — both variables point to the same object (aliasing)
- **static vs instance methods:**
  - static: `Math.abs(-5)` — called via class name
  - instance: `str.length()` — called via object reference

### 1.5 Wrapper Classes

| Primitive | Wrapper | Example |
|-----------|---------|---------|
| `int` | `Integer` | `Integer num = 5;` |
| `double` | `Double` | `Double val = 3.14;` |

- **Autoboxing:** `Integer x = 5;` (int → Integer)
- **Unboxing:** `int y = x;` (Integer → int)
- **Trap:** `Integer x = null; int y = x;` → `NullPointerException`
- **Required for generics:** `ArrayList<Integer>` (cannot use `ArrayList<int>`)

### 1.6 The Scanner Class (Input)

```java
Scanner sc = new Scanner(System.in);  // Read from keyboard
int n = sc.nextInt();
String line = sc.nextLine();
```

---

## Unit 2: Selection and Iteration

> Exam Weight: 25%–35%

### 2.1 Boolean Expressions and Relational Operators

| Operator | Meaning | Example |
|----------|---------|---------|
| `==` | Equal to | `x == 5` |
| `!=` | Not equal to | `x != 0` |
| `<` `>` `<=` `>=` | Comparison | `x >= 10` |

**Note:** For objects (including String), use `equals()` for content comparison; `==` compares reference addresses.

### 2.2 Logical Operators

| Operator | Meaning | Example |
|----------|---------|---------|
| `&&` | Logical AND | `x > 0 && x < 10` |
| `\|\|` | Logical OR | `x < 0 \|\| x > 100` |
| `!` | Logical NOT | `!(x == 5)` |

**Precedence:** `!` > `&&` > `||`

**Short-Circuit Evaluation:**
- `&&`: If the left side is false, the right side is NOT evaluated
- `||`: If the left side is true, the right side is NOT evaluated
- Classic use: `if (x != 0 && 10 / x > 2)` — prevents division by zero

### 2.3 De Morgan's Laws

```
!(A && B)  ≡  !A || !B
!(A || B)  ≡  !A && !B
```

Example: `!(x >= 5 && y < 10)` ≡ `x < 5 || y >= 10`

### 2.4 Conditional Statements

```java
// if-else if-else
if (score >= 90) {
    grade = "A";
} else if (score >= 80) {
    grade = "B";
} else {
    grade = "C";
}
```

**Traps:**
- Independent `if` vs `else if`: Independent if-statements each evaluate; `else if` stops at first match
- Dangling else: `else` matches the nearest unmatched `if`

### 2.5 Loops

**for loop:**
```java
for (int i = 0; i < n; i++) {
    // Executes n times, i = 0, 1, ..., n-1
}
```

**while loop:**
```java
while (condition) {
    // Repeats while condition is true
}
```

**Enhanced for loop (for-each):**
```java
for (int val : array) {
    // Iterates over each element (read-only)
}
```

**Important Traps:**
- Off-by-one errors: `<` vs `<=`, `i = 0` vs `i = 1`
- Infinite loops: loop condition never becomes false
- `break`: immediately exits the loop
- `continue`: skips the rest of the current iteration

### 2.6 Nested Loops

```java
for (int i = 0; i < rows; i++) {
    for (int j = 0; j < cols; j++) {
        // Inner loop runs completely for each outer iteration
    }
}
```

Total executions = outer count × inner count

### 2.7 String Traversal

```java
for (int i = 0; i < s.length(); i++) {
    char ch = s.charAt(i);
    // Or: String sub = s.substring(i, i + 1);
}
```

### 2.8 Informal Runtime Analysis

- Single loop: O(n)
- Nested loops: O(n²)
- Understanding "execution count" is sufficient; Big-O notation is NOT required

---

## Unit 3: Class Creation

> Exam Weight: 10%–18%

### 3.1 Class Structure

```java
public class ClassName {
    // Instance variables (private)
    private int value;
    private String name;

    // Constructor
    public ClassName(int value, String name) {
        this.value = value;
        this.name = name;
    }

    // Accessor method (getter)
    public int getValue() { return value; }

    // Mutator method (setter)
    public void setValue(int v) { value = v; }

    // toString method
    public String toString() {
        return name + ": " + value;
    }
}
```

### 3.2 Core Concepts

**Encapsulation:**
- Instance variables should be `private`
- Access and modify through `public` methods
- Purpose: protect data, hide implementation details

**Constructors:**
- Same name as the class, no return type
- Default constructor: `public ClassName() { }` (no parameters)
- Parameterized constructor: `public ClassName(int x, String s) { ... }`
- Constructor overloading: multiple constructors with different parameter lists
- Constructor chaining: `this(args)` calls another constructor

**The `this` keyword:**
- `this.value`: distinguishes instance variable from parameter
- `this(args)`: calls another constructor from within a constructor

### 3.3 Methods

**Method signature:** `public int calculate(int a, int b)`
- Access modifier: `public` / `private`
- Return type: `int`, `String`, `void` (no return value), etc.
- Method name + parameter list

**Method Overloading:**
- Same name, different parameter lists
- `add(int n)` and `add(int a, int b)` can coexist

**Parameter Passing:**
- Primitives: pass by value — changes inside the method do NOT affect the caller
- Objects: pass reference by value — the method CAN modify the object's contents, but CANNOT make the caller's reference point to a new object

### 3.4 Static Members

```java
private static int count = 0;  // Shared by all instances
public static int getCount() { return count; }  // Called via class name
```

- Static variables: belong to the class, not to any specific object
- Static methods: cannot access instance variables; can only access static members
- Calling convention: `ClassName.methodName()`

### 3.5 Scope

- **Class level:** Instance variables are accessible throughout the class
- **Method level:** Local variables are only accessible within the method/block where declared
- **Name conflict:** Local variables shadow instance variables of the same name; use `this.` to distinguish

---

## Unit 4: Data Collections

> Exam Weight: 30%–40% (The most important unit!)

### 4.1 Arrays

**Declaration and Creation:**
```java
int[] arr = new int[5];              // Default values: 0
int[] arr = {1, 2, 3, 4, 5};        // Initializer list
String[] names = new String[3];     // Default values: null
```

**Key Properties:**
- Fixed length — cannot be changed after creation
- Indices range from 0 to `arr.length - 1`
- Out-of-bounds access throws `ArrayIndexOutOfBoundsException`

**Traversal:**
```java
// Standard for loop (can modify elements)
for (int i = 0; i < arr.length; i++) {
    arr[i] = arr[i] * 2;
}

// Enhanced for loop (read-only traversal)
for (int val : arr) {
    System.out.println(val);
}
```

**Common Array Algorithms:**
- Sum / Average
- Find maximum / minimum
- Linear Search
- Count elements matching a condition
- Shift elements left / right
- Reverse an array

### 4.2 ArrayList

**Declaration and Creation:**
```java
ArrayList<Integer> list = new ArrayList<Integer>();
ArrayList<String> names = new ArrayList<String>();
```

**Essential Methods:**

| Method | Description | Example |
|--------|-------------|---------|
| `add(E obj)` | Append to end | `list.add(5);` |
| `add(int index, E obj)` | Insert at position | `list.add(0, 10);` |
| `get(int index)` | Retrieve element | `list.get(2)` |
| `set(int index, E obj)` | Replace element | `list.set(1, 20)` |
| `remove(int index)` | Remove by index | `list.remove(0)` |
| `remove(Object obj)` | Remove by value | `list.remove(Integer.valueOf(5))` |
| `size()` | Number of elements | `list.size()` |

**CRITICAL TRAP: Two overloads of remove**
```java
list.remove(1);                   // Removes element at INDEX 1
list.remove(Integer.valueOf(1));  // Removes element with VALUE 1
```

**CRITICAL TRAP: Removing while traversing forward**
```java
// WRONG: Forward deletion skips elements
for (int i = 0; i < list.size(); i++) {
    if (condition) list.remove(i);  // After removal, elements shift left; i++ skips the next one
}

// CORRECT: Traverse backward when removing
for (int i = list.size() - 1; i >= 0; i--) {
    if (condition) list.remove(i);
}
```

### 4.3 2D Arrays

**Declaration and Creation:**
```java
int[][] grid = new int[3][4];  // 3 rows, 4 columns
int[][] grid = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};
```

**Key Properties:**
- `grid.length` → number of rows
- `grid[0].length` → number of columns
- `grid[r][c]` → element at row r, column c

**Row-major traversal:**
```java
for (int r = 0; r < grid.length; r++) {
    for (int c = 0; c < grid[r].length; c++) {
        // Process grid[r][c]
    }
}
```

**Column-major traversal:**
```java
for (int c = 0; c < grid[0].length; c++) {
    for (int r = 0; r < grid.length; r++) {
        // Process grid[r][c]
    }
}
```

### 4.4 Searching Algorithms

**Linear Search:** O(n)
```java
for (int i = 0; i < arr.length; i++) {
    if (arr[i] == target) return i;
}
return -1;
```

**Binary Search:** O(log n) — requires a sorted array
```java
int lo = 0, hi = arr.length - 1;
while (lo <= hi) {
    int mid = (lo + hi) / 2;
    if (arr[mid] == target) return mid;
    else if (arr[mid] < target) lo = mid + 1;
    else hi = mid - 1;
}
return -1;
```

### 4.5 Sorting Algorithms

**Selection Sort:** O(n²)
- Each pass finds the minimum value and places it at the end of the sorted portion
- You must be able to trace intermediate states

**Insertion Sort:** O(n²)
- Each pass inserts one element into its correct position within the sorted portion
- You must be able to trace intermediate states

### 4.6 Recursion

**Basic Structure:**
```java
public static int factorial(int n) {
    if (n <= 1) return 1;        // Base case
    return n * factorial(n - 1); // Recursive case
}
```

**Core Concepts:**
- **Base Case:** Termination condition that prevents infinite recursion
- **Recursive Case:** Reduces problem size, moving toward the base case
- **Call Stack:** Each recursive call creates a new frame on the stack
- **StackOverflowError:** Missing or incorrect base case causes infinite recursion

**Common Recursion Patterns:**
- Factorial (n!)
- Fibonacci sequence
- Binary search (recursive version)
- String reversal
- Array sum / find maximum
- Print before and after recursive call (mirror output)

### 4.7 File I/O (NEW for 2026)

**Reading a text file:**
```java
import java.io.File;
import java.util.Scanner;

File file = new File("data.txt");
Scanner reader = new Scanner(file);

while (reader.hasNextLine()) {
    String line = reader.nextLine();
    // Process each line
}
reader.close();
```

**Scanner Methods (for file reading):**

| Method | Description |
|--------|-------------|
| `nextInt()` | Read next int |
| `nextDouble()` | Read next double |
| `nextLine()` | Read next line (String) |
| `next()` | Read next token (space-delimited) |
| `hasNext()` | Check if more input exists |
| `hasNextLine()` | Check if another line exists |
| `hasNextInt()` | Check if next token is an int |

### 4.8 Dataset Processing (NEW for 2026)

- Read data from files into an ArrayList
- Filter, aggregate, and analyze datasets
- Ethical considerations in data collection

---

## Java Quick Reference Sheet — Key Methods

> These methods appear on the reference sheet provided during the FRQ section only.

### String Class
```
int length()
String substring(int from, int to)
String substring(int from)
int indexOf(String str)
int compareTo(String other)
boolean equals(String other)
```

### Math Class
```
static int abs(int x)
static double abs(double x)
static double pow(double base, double exponent)
static double sqrt(double x)
static double random()  // [0.0, 1.0)
```

### ArrayList Class
```
int size()
boolean add(E obj)
void add(int index, E obj)
E get(int index)
E set(int index, E obj)
E remove(int index)
```

### Scanner Class (NEW for 2026)
```
int nextInt()
String nextLine()
boolean hasNext()
```

---

## Top 10 Most Common Mistakes

1. **Integer division truncation:** `7/2 = 3`, not 3.5
2. **== vs equals():** Always use `equals()` for object content comparison
3. **String immutability:** `s.toUpperCase()` does NOT modify `s` itself
4. **Independent if vs else-if:** The former checks every condition; the latter stops at the first match
5. **Forward deletion in ArrayList skips elements:** Always traverse backward when removing
6. **remove(int) vs remove(Integer):** Index-based removal vs value-based removal
7. **Reference aliasing:** After `b = a`, modifying b's contents also affects a
8. **Reassigning a reference inside a method:** Does NOT affect the caller's reference
9. **Recursion tracing:** Draw the complete call stack; pay attention to the return value propagation order
10. **2D array dimensions:** `grid.length` is the number of rows; `grid[0].length` is the number of columns

---

## Estimated Question Distribution (42 MCQs)

| Unit | Weight | Estimated Questions |
|------|--------|---------------------|
| Unit 1 | 15–25% | 6–10 |
| Unit 2 | 25–35% | 10–15 |
| Unit 3 | 10–18% | 4–8 |
| Unit 4 | 30–40% | 13–17 |

---

## FRQ Types (2026 Edition)

| Question | Type | Description |
|----------|------|-------------|
| Q1 | Methods and Control Structures | Writing methods with conditionals and loops |
| Q2 | Class Design | Designing a complete class from specification |
| Q3 | Data Analysis with ArrayList | ArrayList-based data analysis (no longer tests arrays) |
| Q4 | 2D Array | 2D array algorithms |

---

## Companion Practice Sets (by Difficulty)

| # | File | Questions | Difficulty |
|---|------|-----------|------------|
| 01 | Fundamentals — 65 Questions Covering All Topics | 65 | ★★ |
| 02 | Intermediate — 40 Code Tracing Questions | 40 | ★★★ |
| 03 | Advanced — 20 Recursion & Reference Traps | 20 | ★★★★ |
| 04 | Final Sprint — 40 Comprehensive Hard Problems | 40 | ★★★★★ |

---

*Based on the College Board 2025–2026 AP Computer Science A Official CED*
*Last updated: March 2026*
