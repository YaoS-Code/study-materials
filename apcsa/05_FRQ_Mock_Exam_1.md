# 2026 AP Computer Science A — FRQ Mock Exam 1

> **Time:** 90 minutes for all 4 questions
> **Instructions:** Write your answers in Java. Assume all necessary imports are included. You may refer to the Java Quick Reference Sheet.

---

## Question 1: Methods and Control Structures

A school uses a grading system that converts numeric scores to letter grades and calculates grade point averages (GPA). The following `GradeCalculator` class has been partially implemented.

```java
public class GradeCalculator
{
    /** Returns the letter grade corresponding to a numeric score.
     *  Score range and corresponding grades:
     *    90-100 → "A"
     *    80-89  → "B"
     *    70-79  → "C"
     *    60-69  → "D"
     *    below 60 → "F"
     *  Precondition: 0 <= score <= 100
     */
    public static String getLetterGrade(int score)
    { /* to be implemented in part (a) */ }

    /** Returns the grade points for a given letter grade.
     *  "A" → 4.0, "B" → 3.0, "C" → 2.0, "D" → 1.0, "F" → 0.0
     *  Precondition: grade is one of "A", "B", "C", "D", "F"
     */
    public static double getGradePoints(String grade)
    { /* to be implemented in part (b) */ }

    /** Returns the GPA (grade point average) for an array of numeric scores.
     *  The GPA is the average of the grade points corresponding to each score.
     *  Precondition: scores.length > 0
     *               Each element of scores is between 0 and 100 inclusive.
     */
    public static double calculateGPA(int[] scores)
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `getLetterGrade` method.

```java
public static String getLetterGrade(int score)
```

### Part (b)

Write the `getGradePoints` method.

```java
public static double getGradePoints(String grade)
```

### Part (c)

Write the `calculateGPA` method. Your solution must call `getLetterGrade` and `getGradePoints`.

```java
public static double calculateGPA(int[] scores)
```

---

## Question 2: Class Design

A local library tracks books in its collection. Each book has a title, an author, a number of pages, and a checked-out status. You will write the complete `Book` class.

The `Book` class must meet the following specifications:

- **Instance variables:** title (String), author (String), pages (int), checkedOut (boolean)
- **Constructor:** Takes the title, author, and number of pages as parameters. A new book starts as NOT checked out.
- **`checkOut` method:** If the book is not currently checked out, marks it as checked out and returns `true`. If it is already checked out, returns `false`.
- **`returnBook` method:** Marks the book as not checked out (regardless of current status).
- **`isLong` method:** Returns `true` if the book has more than 300 pages, `false` otherwise.
- **`toString` method:** Returns a String in the format `"Title by Author (Pages pages)"`. If the book is checked out, append `" [CHECKED OUT]"`.

For example, if a `Book` object represents a book titled "1984" by "George Orwell" with 328 pages that is currently checked out, calling `toString()` would return:

```
"1984 by George Orwell (328 pages) [CHECKED OUT]"
```

Write the complete `Book` class, including all instance variables, the constructor, and all required methods.

---

## Question 3: Data Analysis with ArrayList

A streaming service tracks how many minutes each user watched per day. The data is stored in an `ArrayList<Integer>` where each element represents the number of minutes watched on a consecutive day.

The `StreamingAnalyzer` class provides methods to analyze viewing habits.

```java
public class StreamingAnalyzer
{
    private ArrayList<Integer> dailyMinutes;

    /** Constructs a StreamingAnalyzer with the given viewing data.
     *  Precondition: data.size() > 0
     *                All elements of data are >= 0
     */
    public StreamingAnalyzer(ArrayList<Integer> data)
    {
        dailyMinutes = data;
    }

    /** Returns the number of "binge days" in the viewing data.
     *  A binge day is any day where the user watched strictly more than
     *  the given threshold number of minutes.
     */
    public int countBingeDays(int threshold)
    { /* to be implemented in part (a) */ }

    /** Removes all days from dailyMinutes where the user watched
     *  0 minutes. The relative order of remaining elements is preserved.
     *  Returns the number of elements removed.
     *
     *  For example, if dailyMinutes is [120, 0, 45, 0, 0, 90],
     *  after calling removeInactiveDays(), dailyMinutes would be
     *  [120, 45, 90] and the method would return 3.
     */
    public int removeInactiveDays()
    { /* to be implemented in part (b) */ }

    /** Returns the longest streak of consecutive days where the user
     *  watched at least minMinutes minutes each day.
     *  If no day meets the threshold, returns 0.
     *
     *  For example, if dailyMinutes is [50, 120, 90, 30, 60, 80, 75]
     *  and minMinutes is 60, the method returns 3 (for days with
     *  values 60, 80, 75 at the end).
     */
    public int longestActiveStreak(int minMinutes)
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `countBingeDays` method.

### Part (b)

Write the `removeInactiveDays` method.

### Part (c)

Write the `longestActiveStreak` method.

---

## Question 4: 2D Array

A concert hall has a seating chart represented as a 2D array of boolean values, where `true` indicates a seat is occupied and `false` indicates the seat is available. The `SeatingChart` class provides methods to manage the seating.

```java
public class SeatingChart
{
    private boolean[][] seats;

    /** Constructs a SeatingChart with the given seating data.
     *  seats[r][c] == true means row r, seat c is occupied.
     */
    public SeatingChart(boolean[][] seatingData)
    {
        seats = seatingData;
    }

    /** Returns the total number of empty (available) seats
     *  in the concert hall.
     */
    public int countEmptySeats()
    { /* to be implemented in part (a) */ }

    /** Returns true if there exists a group of consecutive empty seats
     *  of the given size in the specified row, false otherwise.
     *  Precondition: 0 <= row < seats.length
     *                groupSize > 0
     */
    public boolean hasGroupAvailable(int row, int groupSize)
    { /* to be implemented in part (b) */ }

    /** Returns a 1D array where each element represents the number of
     *  occupied seats in the corresponding row.
     *  The length of the returned array equals the number of rows.
     *
     *  For example, if seats is:
     *  {{true, false, true},
     *   {false, false, false},
     *   {true, true, true}}
     *  the method returns {2, 0, 3}.
     */
    public int[] occupancyByRow()
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `countEmptySeats` method.

### Part (b)

Write the `hasGroupAvailable` method.

### Part (c)

Write the `occupancyByRow` method.

---

---

# Mock Exam 1 — Solutions and Scoring Guidelines

---

## Question 1 Solutions

### Part (a) — getLetterGrade (3 points)

```java
public static String getLetterGrade(int score)
{
    if (score >= 90)
        return "A";
    else if (score >= 80)
        return "B";
    else if (score >= 70)
        return "C";
    else if (score >= 60)
        return "D";
    else
        return "F";
}
```

**Scoring:**
- +1 Correctly identifies at least one boundary (e.g., >= 90 for "A")
- +1 Correctly handles all five grade ranges
- +1 Returns the correct String for each range

### Part (b) — getGradePoints (2 points)

```java
public static double getGradePoints(String grade)
{
    if (grade.equals("A"))
        return 4.0;
    else if (grade.equals("B"))
        return 3.0;
    else if (grade.equals("C"))
        return 2.0;
    else if (grade.equals("D"))
        return 1.0;
    else
        return 0.0;
}
```

**Scoring:**
- +1 Uses `.equals()` to compare Strings (not `==`)
- +1 Returns correct grade point values for all five grades

### Part (c) — calculateGPA (4 points)

```java
public static double calculateGPA(int[] scores)
{
    double total = 0;
    for (int score : scores)
    {
        String letter = getLetterGrade(score);
        total += getGradePoints(letter);
    }
    return total / scores.length;
}
```

**Scoring:**
- +1 Loops through all elements of the scores array
- +1 Calls `getLetterGrade` for each score
- +1 Calls `getGradePoints` for each letter grade
- +1 Correctly computes and returns the average

---

## Question 2 Solution — Book Class (9 points)

```java
public class Book
{
    private String title;
    private String author;
    private int pages;
    private boolean checkedOut;

    public Book(String title, String author, int pages)
    {
        this.title = title;
        this.author = author;
        this.pages = pages;
        this.checkedOut = false;
    }

    public boolean checkOut()
    {
        if (!checkedOut)
        {
            checkedOut = true;
            return true;
        }
        return false;
    }

    public void returnBook()
    {
        checkedOut = false;
    }

    public boolean isLong()
    {
        return pages > 300;
    }

    public String toString()
    {
        String result = title + " by " + author + " (" + pages + " pages)";
        if (checkedOut)
        {
            result += " [CHECKED OUT]";
        }
        return result;
    }
}
```

**Scoring:**
- +1 Declares all four instance variables as `private`
- +1 Constructor correctly initializes all instance variables; `checkedOut` set to `false`
- +1 `checkOut` returns `true` and updates state only when not already checked out
- +1 `checkOut` returns `false` when already checked out
- +1 `returnBook` correctly sets `checkedOut` to `false`
- +1 `isLong` returns correct boolean based on page count > 300
- +1 `toString` returns correctly formatted String
- +1 `toString` appends "[CHECKED OUT]" only when book is checked out
- +1 No major errors (all methods have correct signatures, class compiles)

---

## Question 3 Solutions

### Part (a) — countBingeDays (2 points)

```java
public int countBingeDays(int threshold)
{
    int count = 0;
    for (int minutes : dailyMinutes)
    {
        if (minutes > threshold)
        {
            count++;
        }
    }
    return count;
}
```

**Scoring:**
- +1 Loops through all elements of dailyMinutes
- +1 Correctly counts and returns elements strictly greater than threshold

### Part (b) — removeInactiveDays (4 points)

```java
public int removeInactiveDays()
{
    int removed = 0;
    for (int i = dailyMinutes.size() - 1; i >= 0; i--)
    {
        if (dailyMinutes.get(i) == 0)
        {
            dailyMinutes.remove(i);
            removed++;
        }
    }
    return removed;
}
```

**Scoring:**
- +1 Accesses elements of dailyMinutes using `get()` or enhanced for loop
- +1 Correctly identifies elements equal to 0
- +1 Removes all zero-valued elements without skipping any (traverses backward or adjusts index)
- +1 Returns the correct count of removed elements

### Part (c) — longestActiveStreak (3 points)

```java
public int longestActiveStreak(int minMinutes)
{
    int longest = 0;
    int current = 0;
    for (int minutes : dailyMinutes)
    {
        if (minutes >= minMinutes)
        {
            current++;
            if (current > longest)
            {
                longest = current;
            }
        }
        else
        {
            current = 0;
        }
    }
    return longest;
}
```

**Scoring:**
- +1 Iterates through all elements of dailyMinutes
- +1 Correctly tracks the length of the current consecutive streak (>= minMinutes)
- +1 Correctly identifies and returns the longest streak; returns 0 if none

---

## Question 4 Solutions

### Part (a) — countEmptySeats (2 points)

```java
public int countEmptySeats()
{
    int count = 0;
    for (int r = 0; r < seats.length; r++)
    {
        for (int c = 0; c < seats[r].length; c++)
        {
            if (!seats[r][c])
            {
                count++;
            }
        }
    }
    return count;
}
```

**Scoring:**
- +1 Correctly traverses all elements of the 2D array
- +1 Correctly counts and returns the number of `false` values

### Part (b) — hasGroupAvailable (4 points)

```java
public boolean hasGroupAvailable(int row, int groupSize)
{
    int consecutive = 0;
    for (int c = 0; c < seats[row].length; c++)
    {
        if (!seats[row][c])
        {
            consecutive++;
            if (consecutive >= groupSize)
            {
                return true;
            }
        }
        else
        {
            consecutive = 0;
        }
    }
    return false;
}
```

**Scoring:**
- +1 Iterates through the specified row only
- +1 Correctly tracks consecutive empty seats (`false` values)
- +1 Resets the counter when an occupied seat (`true`) is encountered
- +1 Returns `true` when a group of the required size is found; `false` otherwise

### Part (c) — occupancyByRow (3 points)

```java
public int[] occupancyByRow()
{
    int[] result = new int[seats.length];
    for (int r = 0; r < seats.length; r++)
    {
        int count = 0;
        for (int c = 0; c < seats[r].length; c++)
        {
            if (seats[r][c])
            {
                count++;
            }
        }
        result[r] = count;
    }
    return result;
}
```

**Scoring:**
- +1 Creates and returns an array of the correct size (number of rows)
- +1 Correctly traverses each row counting occupied seats (`true` values)
- +1 Stores the correct count for each row in the result array

---

## Scoring Summary — Mock Exam 1

| Question | Topic | Points |
|----------|-------|--------|
| Q1(a) | getLetterGrade | 3 |
| Q1(b) | getGradePoints | 2 |
| Q1(c) | calculateGPA | 4 |
| Q2 | Book class | 9 |
| Q3(a) | countBingeDays | 2 |
| Q3(b) | removeInactiveDays | 4 |
| Q3(c) | longestActiveStreak | 3 |
| Q4(a) | countEmptySeats | 2 |
| Q4(b) | hasGroupAvailable | 4 |
| Q4(c) | occupancyByRow | 3 |
| **Total** | | **36** |
