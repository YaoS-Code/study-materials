# 2026 AP Computer Science A — FRQ Mock Exam 2

> **Time:** 90 minutes for all 4 questions
> **Instructions:** Write your answers in Java. Assume all necessary imports are included. You may refer to the Java Quick Reference Sheet.

---

## Question 1: Methods and Control Structures

A temperature monitoring system collects hourly readings and needs to analyze them. The `TemperatureAnalyzer` class provides utility methods for this purpose.

```java
public class TemperatureAnalyzer
{
    /** Returns "Hot" if temp > 85, "Warm" if 65 < temp <= 85,
     *  "Cool" if 45 < temp <= 65, and "Cold" if temp <= 45.
     */
    public static String classifyTemp(double temp)
    { /* to be implemented in part (a) */ }

    /** Returns true if the temperatures in the array represent a
     *  "heat wave" — defined as 3 or more consecutive readings
     *  that are classified as "Hot".
     *  Precondition: temps.length >= 3
     */
    public static boolean isHeatWave(double[] temps)
    { /* to be implemented in part (b) */ }

    /** Returns the largest difference between any two consecutive
     *  temperature readings in the array.
     *  For example, if temps is {72.0, 68.5, 75.0, 64.0},
     *  the consecutive differences are |72.0-68.5|=3.5,
     *  |68.5-75.0|=6.5, |75.0-64.0|=11.0, so the method returns 11.0.
     *  Precondition: temps.length >= 2
     */
    public static double maxSwing(double[] temps)
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `classifyTemp` method.

```java
public static String classifyTemp(double temp)
```

### Part (b)

Write the `isHeatWave` method. Your implementation must call `classifyTemp`.

```java
public static boolean isHeatWave(double[] temps)
```

### Part (c)

Write the `maxSwing` method.

```java
public static double maxSwing(double[] temps)
```

---

## Question 2: Class Design

A fitness tracker monitors a user's daily steps. You will write the complete `StepTracker` class.

The `StepTracker` class must meet the following specifications:

- **Instance variables:** a daily step goal (int), the total number of steps recorded across all days (int), the total number of days tracked (int), and the number of days where the step goal was met or exceeded (int).
- **Constructor:** Takes a single parameter representing the daily step goal. All counters start at 0.
- **`addDailySteps` method:** Takes an int parameter for the number of steps walked in a day. Updates the total steps, increments the number of days tracked, and if the steps meet or exceed the goal, increments the active days count. Precondition: the parameter is >= 0.
- **`getAverageSteps` method:** Returns the average number of steps per day as a `double`. If no days have been tracked, returns 0.0.
- **`getActiveRate` method:** Returns the percentage (0.0 to 100.0) of days where the goal was met. If no days have been tracked, returns 0.0.
- **`toString` method:** Returns a String in the format: `"StepTracker[goal=X, days=Y, avg=Z.Z, activeRate=W.W%]"` where Z.Z is the average steps rounded to one decimal place and W.W is the active rate rounded to one decimal place.

For example:
```java
StepTracker t = new StepTracker(10000);
t.addDailySteps(12000);
t.addDailySteps(8000);
t.addDailySteps(11000);
System.out.println(t.getAverageSteps());  // 10333.333...
System.out.println(t.getActiveRate());    // 66.666...
```

Write the complete `StepTracker` class, including all instance variables, the constructor, and all required methods.

---

## Question 3: Data Analysis with ArrayList

A school collects student test scores and needs to perform various analyses. The `ScoreAnalyzer` class processes an `ArrayList<Integer>` of scores.

```java
public class ScoreAnalyzer
{
    private ArrayList<Integer> scores;

    /** Constructs a ScoreAnalyzer with the given score data.
     *  Precondition: data.size() > 0
     *                All elements are between 0 and 100 inclusive.
     */
    public ScoreAnalyzer(ArrayList<Integer> data)
    {
        scores = data;
    }

    /** Returns an ArrayList containing only the scores that are
     *  strictly above the average of all scores.
     *  The returned list preserves the original order.
     *
     *  For example, if scores is [70, 85, 60, 90, 75],
     *  the average is 76.0, so the method returns [85, 90].
     */
    public ArrayList<Integer> getAboveAverage()
    { /* to be implemented in part (a) */ }

    /** Replaces every score below minScore with the value minScore
     *  (a "curve" that raises failing grades to a minimum).
     *  Returns the number of scores that were changed.
     *
     *  For example, if scores is [45, 80, 55, 92, 38] and
     *  minScore is 50, after calling curveScores(50),
     *  scores becomes [50, 80, 55, 92, 50] and returns 2.
     */
    public int curveScores(int minScore)
    { /* to be implemented in part (b) */ }

    /** Returns true if the scores list is sorted in non-decreasing
     *  order, false otherwise.
     *
     *  For example:
     *  [60, 70, 70, 85, 90] → true
     *  [90, 85, 70, 60] → false
     *  [80] → true
     */
    public boolean isSorted()
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `getAboveAverage` method.

### Part (b)

Write the `curveScores` method.

### Part (c)

Write the `isSorted` method.

---

## Question 4: 2D Array

A digital image is represented as a 2D array of integers, where each value is a grayscale pixel intensity from 0 (black) to 255 (white). The `ImageProcessor` class provides methods to manipulate the image.

```java
public class ImageProcessor
{
    private int[][] pixels;

    /** Constructs an ImageProcessor with the given pixel data.
     *  Precondition: pixels has at least 1 row and 1 column.
     *                All values are between 0 and 255 inclusive.
     */
    public ImageProcessor(int[][] pixelData)
    {
        pixels = pixelData;
    }

    /** Returns a new 2D array that is the "negative" of the image.
     *  Each pixel value p is replaced by (255 - p).
     *  The original pixels array is NOT modified.
     *
     *  For example, if pixels is:
     *  {{0, 128, 255},
     *   {50, 200, 100}}
     *  the method returns:
     *  {{255, 127, 0},
     *   {205, 55, 155}}
     */
    public int[][] getNegative()
    { /* to be implemented in part (a) */ }

    /** Returns the average pixel intensity of the entire image
     *  as a double.
     */
    public double getAverageIntensity()
    { /* to be implemented in part (b) */ }

    /** Applies a simple blur to the image by replacing each pixel
     *  (that is NOT on the border) with the average of itself and
     *  its 4 direct neighbors (up, down, left, right).
     *  The average is computed as an integer (truncated).
     *  Border pixels (first/last row and first/last column) remain unchanged.
     *
     *  The blur must use the ORIGINAL pixel values for all calculations
     *  (not values that have already been blurred in this pass).
     *
     *  For example, for the center pixel in a 3x3 image:
     *  {{10, 20, 30},
     *   {40, 50, 60},
     *   {70, 80, 90}}
     *  The center pixel becomes (50 + 20 + 80 + 40 + 60) / 5 = 50.
     *  Border pixels remain unchanged.
     */
    public void blur()
    { /* to be implemented in part (c) */ }
}
```

### Part (a)

Write the `getNegative` method.

### Part (b)

Write the `getAverageIntensity` method.

### Part (c)

Write the `blur` method.

---

---

# Mock Exam 2 — Solutions and Scoring Guidelines

---

## Question 1 Solutions

### Part (a) — classifyTemp (3 points)

```java
public static String classifyTemp(double temp)
{
    if (temp > 85)
        return "Hot";
    else if (temp > 65)
        return "Warm";
    else if (temp > 45)
        return "Cool";
    else
        return "Cold";
}
```

**Scoring:**
- +1 Correctly checks at least one boundary condition
- +1 Correctly handles all four temperature ranges
- +1 Returns the correct String for each range

### Part (b) — isHeatWave (4 points)

```java
public static boolean isHeatWave(double[] temps)
{
    int hotCount = 0;
    for (int i = 0; i < temps.length; i++)
    {
        if (classifyTemp(temps[i]).equals("Hot"))
        {
            hotCount++;
            if (hotCount >= 3)
                return true;
        }
        else
        {
            hotCount = 0;
        }
    }
    return false;
}
```

**Scoring:**
- +1 Iterates through the entire array
- +1 Calls `classifyTemp` for each element
- +1 Correctly tracks consecutive "Hot" readings (resets counter on non-Hot)
- +1 Returns `true` when 3+ consecutive Hot found; `false` otherwise

### Part (c) — maxSwing (2 points)

```java
public static double maxSwing(double[] temps)
{
    double max = 0;
    for (int i = 1; i < temps.length; i++)
    {
        double diff = Math.abs(temps[i] - temps[i - 1]);
        if (diff > max)
        {
            max = diff;
        }
    }
    return max;
}
```

**Scoring:**
- +1 Correctly computes absolute difference between consecutive elements
- +1 Returns the maximum of all consecutive differences

---

## Question 2 Solution — StepTracker Class (9 points)

```java
public class StepTracker
{
    private int goal;
    private int totalSteps;
    private int totalDays;
    private int activeDays;

    public StepTracker(int goal)
    {
        this.goal = goal;
        this.totalSteps = 0;
        this.totalDays = 0;
        this.activeDays = 0;
    }

    public void addDailySteps(int steps)
    {
        totalSteps += steps;
        totalDays++;
        if (steps >= goal)
        {
            activeDays++;
        }
    }

    public double getAverageSteps()
    {
        if (totalDays == 0)
            return 0.0;
        return (double) totalSteps / totalDays;
    }

    public double getActiveRate()
    {
        if (totalDays == 0)
            return 0.0;
        return (double) activeDays / totalDays * 100.0;
    }

    public String toString()
    {
        double avg = getAverageSteps();
        double rate = getActiveRate();
        return String.format("StepTracker[goal=%d, days=%d, avg=%.1f, activeRate=%.1f%%]",
                             goal, totalDays, avg, rate);
    }
}
```

**Scoring:**
- +1 Declares all instance variables as `private` with correct types
- +1 Constructor correctly initializes goal and sets counters to 0
- +1 `addDailySteps` correctly updates `totalSteps` and `totalDays`
- +1 `addDailySteps` correctly increments `activeDays` when steps >= goal
- +1 `getAverageSteps` computes correct average using double division
- +1 `getAverageSteps` handles zero-days case (returns 0.0)
- +1 `getActiveRate` computes correct percentage
- +1 `getActiveRate` handles zero-days case
- +1 `toString` returns correctly formatted String

---

## Question 3 Solutions

### Part (a) — getAboveAverage (4 points)

```java
public ArrayList<Integer> getAboveAverage()
{
    double sum = 0;
    for (int s : scores)
    {
        sum += s;
    }
    double avg = sum / scores.size();

    ArrayList<Integer> result = new ArrayList<Integer>();
    for (int s : scores)
    {
        if (s > avg)
        {
            result.add(s);
        }
    }
    return result;
}
```

**Scoring:**
- +1 Correctly computes the sum of all scores
- +1 Correctly computes the average (double division)
- +1 Iterates through scores and selects those strictly above the average
- +1 Returns a new ArrayList containing the correct elements in order

### Part (b) — curveScores (3 points)

```java
public int curveScores(int minScore)
{
    int count = 0;
    for (int i = 0; i < scores.size(); i++)
    {
        if (scores.get(i) < minScore)
        {
            scores.set(i, minScore);
            count++;
        }
    }
    return count;
}
```

**Scoring:**
- +1 Iterates through scores using index-based access
- +1 Correctly replaces elements below minScore using `set()`
- +1 Returns the correct count of changed elements

### Part (c) — isSorted (2 points)

```java
public boolean isSorted()
{
    for (int i = 0; i < scores.size() - 1; i++)
    {
        if (scores.get(i) > scores.get(i + 1))
        {
            return false;
        }
    }
    return true;
}
```

**Scoring:**
- +1 Correctly compares each pair of consecutive elements
- +1 Returns `false` as soon as a pair is out of order; `true` if fully traversed

---

## Question 4 Solutions

### Part (a) — getNegative (3 points)

```java
public int[][] getNegative()
{
    int rows = pixels.length;
    int cols = pixels[0].length;
    int[][] result = new int[rows][cols];
    for (int r = 0; r < rows; r++)
    {
        for (int c = 0; c < cols; c++)
        {
            result[r][c] = 255 - pixels[r][c];
        }
    }
    return result;
}
```

**Scoring:**
- +1 Creates a new 2D array with correct dimensions
- +1 Correctly computes 255 - p for each pixel
- +1 Returns the new array; original pixels array is not modified

### Part (b) — getAverageIntensity (2 points)

```java
public double getAverageIntensity()
{
    double sum = 0;
    int count = 0;
    for (int r = 0; r < pixels.length; r++)
    {
        for (int c = 0; c < pixels[r].length; c++)
        {
            sum += pixels[r][c];
            count++;
        }
    }
    return sum / count;
}
```

**Scoring:**
- +1 Correctly traverses all elements and computes the sum
- +1 Returns the average as a double (correct division)

### Part (c) — blur (4 points)

```java
public void blur()
{
    int rows = pixels.length;
    int cols = pixels[0].length;

    // Copy original values
    int[][] original = new int[rows][cols];
    for (int r = 0; r < rows; r++)
    {
        for (int c = 0; c < cols; c++)
        {
            original[r][c] = pixels[r][c];
        }
    }

    // Blur non-border pixels using original values
    for (int r = 1; r < rows - 1; r++)
    {
        for (int c = 1; c < cols - 1; c++)
        {
            pixels[r][c] = (original[r][c] + original[r-1][c]
                          + original[r+1][c] + original[r][c-1]
                          + original[r][c+1]) / 5;
        }
    }
}
```

**Scoring:**
- +1 Creates a copy of the original pixel data before modifying
- +1 Only modifies non-border pixels (rows 1 to rows-2, cols 1 to cols-2)
- +1 Correctly accesses the 4 neighbors (up, down, left, right) from original values
- +1 Computes the integer average of 5 values (pixel + 4 neighbors) and stores in pixels

---

## Scoring Summary — Mock Exam 2

| Question | Topic | Points |
|----------|-------|--------|
| Q1(a) | classifyTemp | 3 |
| Q1(b) | isHeatWave | 4 |
| Q1(c) | maxSwing | 2 |
| Q2 | StepTracker class | 9 |
| Q3(a) | getAboveAverage | 4 |
| Q3(b) | curveScores | 3 |
| Q3(c) | isSorted | 2 |
| Q4(a) | getNegative | 3 |
| Q4(b) | getAverageIntensity | 2 |
| Q4(c) | blur | 4 |
| **Total** | | **36** |
