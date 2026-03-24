# 2026 AP CSA — FRQ Topic-Specific Practice

> Extra practice questions organized by FRQ type. Each question includes a full solution and scoring rubric.

---

---

## Part A: Methods and Control Structures (3 Extra Questions)

---

### A1. Password Validator

A website requires passwords to meet the following criteria:
- At least 8 characters long
- Contains at least one uppercase letter (A–Z)
- Contains at least one digit (0–9)

```java
public class PasswordValidator
{
    /** Returns true if ch is an uppercase letter (A-Z), false otherwise. */
    public static boolean isUpperCase(char ch)
    { /* to be implemented in part (i) */ }

    /** Returns true if ch is a digit (0-9), false otherwise. */
    public static boolean isDigit(char ch)
    { /* to be implemented in part (ii) */ }

    /** Returns true if password meets all three criteria described above,
     *  false otherwise.
     *  Your solution must call isUpperCase and isDigit.
     */
    public static boolean isValid(String password)
    { /* to be implemented in part (iii) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (i)
public static boolean isUpperCase(char ch)
{
    return ch >= 'A' && ch <= 'Z';
}

// Part (ii)
public static boolean isDigit(char ch)
{
    return ch >= '0' && ch <= '9';
}

// Part (iii)
public static boolean isValid(String password)
{
    if (password.length() < 8)
        return false;

    boolean hasUpper = false;
    boolean hasDigit = false;

    for (int i = 0; i < password.length(); i++)
    {
        char ch = password.charAt(i);
        if (isUpperCase(ch))
            hasUpper = true;
        if (isDigit(ch))
            hasDigit = true;
    }
    return hasUpper && hasDigit;
}
```

**Scoring (9 points):**
- +1 `isUpperCase` correctly checks range 'A' to 'Z'
- +1 `isDigit` correctly checks range '0' to '9'
- +1 `isValid` checks length >= 8
- +1 `isValid` iterates through all characters in password
- +1 Calls `isUpperCase` in the loop
- +1 Calls `isDigit` in the loop
- +1 Correctly tracks whether at least one uppercase was found
- +1 Correctly tracks whether at least one digit was found
- +1 Returns true only when all three conditions are met

---

### A2. Encryption — Caesar Cipher

A simple encryption shifts each letter in a message by a fixed number of positions in the alphabet, wrapping around from Z to A.

```java
public class CaesarCipher
{
    /** Shifts a single uppercase letter by the given number of positions.
     *  Wraps around: 'Z' shifted by 1 becomes 'A'.
     *  Precondition: ch is an uppercase letter (A-Z), shift >= 0
     */
    public static char shiftChar(char ch, int shift)
    { /* to be implemented in part (a) */ }

    /** Encrypts the given message by shifting every uppercase letter
     *  by the given amount. Non-uppercase characters remain unchanged.
     *  Precondition: shift >= 0
     */
    public static String encrypt(String message, int shift)
    { /* to be implemented in part (b) */ }
}
```

Write both methods.

**Solution:**

```java
// Part (a)
public static char shiftChar(char ch, int shift)
{
    int shifted = (ch - 'A' + shift) % 26;
    return (char)('A' + shifted);
}

// Part (b)
public static String encrypt(String message, int shift)
{
    String result = "";
    for (int i = 0; i < message.length(); i++)
    {
        char ch = message.charAt(i);
        if (ch >= 'A' && ch <= 'Z')
        {
            result += shiftChar(ch, shift);
        }
        else
        {
            result += ch;
        }
    }
    return result;
}
```

**Scoring (9 points):**
- +1 `shiftChar` correctly computes position relative to 'A'
- +1 `shiftChar` uses modulo 26 for wraparound
- +1 `shiftChar` returns the correct shifted character
- +1 `encrypt` iterates through all characters of message
- +1 `encrypt` correctly identifies uppercase letters
- +1 `encrypt` calls `shiftChar` for uppercase letters
- +1 `encrypt` leaves non-uppercase characters unchanged
- +1 `encrypt` builds and returns the encrypted string
- +1 No off-by-one or type conversion errors

---

### A3. Number Formatting

```java
public class NumberFormatter
{
    /** Returns the number of digits in n.
     *  Precondition: n > 0
     *  Example: digitCount(4207) returns 4
     */
    public static int digitCount(int n)
    { /* to be implemented in part (a) */ }

    /** Returns a string representation of n with commas inserted
     *  every 3 digits from the right.
     *  Precondition: n >= 0
     *  Examples: formatWithCommas(1234567) returns "1,234,567"
     *            formatWithCommas(42) returns "42"
     *            formatWithCommas(1000) returns "1,000"
     */
    public static String formatWithCommas(int n)
    { /* to be implemented in part (b) */ }
}
```

Write both methods.

**Solution:**

```java
// Part (a)
public static int digitCount(int n)
{
    int count = 0;
    while (n > 0)
    {
        n /= 10;
        count++;
    }
    return count;
}

// Part (b)
public static String formatWithCommas(int n)
{
    String numStr = "" + n;
    String result = "";
    int count = 0;
    for (int i = numStr.length() - 1; i >= 0; i--)
    {
        if (count > 0 && count % 3 == 0)
        {
            result = "," + result;
        }
        result = numStr.substring(i, i + 1) + result;
        count++;
    }
    return result;
}
```

**Scoring (9 points):**
- +1 `digitCount` uses a loop dividing by 10
- +1 `digitCount` correctly counts and returns the number of digits
- +1 `formatWithCommas` converts int to String correctly
- +1 Traverses the number string from right to left
- +1 Inserts commas at every 3rd position from the right
- +1 Does not insert a comma at the very beginning
- +1 Handles numbers with fewer than 4 digits (no comma needed)
- +1 Handles numbers at exact multiples (e.g., 1000)
- +1 Returns the correctly formatted string

---

---

## Part B: Class Design (3 Extra Questions)

---

### B1. Thermostat

Design a `Thermostat` class with the following specifications:

- **Instance variables:** target temperature (int), current temperature (int), whether the system is on (boolean), and mode (String — either "heat" or "cool")
- **Constructor:** Takes the target temperature. Current temperature starts at 68. System starts OFF. Mode starts as "heat".
- **`turnOn` method:** Turns the system on.
- **`turnOff` method:** Turns the system off.
- **`setMode` method:** Takes a String parameter ("heat" or "cool") and sets the mode. Precondition: parameter is "heat" or "cool".
- **`setTarget` method:** Takes an int and sets the target temperature. Precondition: parameter is between 50 and 90 inclusive.
- **`update` method:** If the system is on, adjusts current temperature by 1 degree toward the target. In "heat" mode, only increases (does nothing if current >= target). In "cool" mode, only decreases (does nothing if current <= target). If system is off, does nothing.
- **`getStatus` method:** Returns a String. If system is off, returns "OFF". If current equals target, returns "TARGET REACHED". Otherwise returns "HEATING" or "COOLING" based on mode.

Write the complete `Thermostat` class.

**Solution:**

```java
public class Thermostat
{
    private int target;
    private int current;
    private boolean isOn;
    private String mode;

    public Thermostat(int target)
    {
        this.target = target;
        this.current = 68;
        this.isOn = false;
        this.mode = "heat";
    }

    public void turnOn()
    {
        isOn = true;
    }

    public void turnOff()
    {
        isOn = false;
    }

    public void setMode(String mode)
    {
        this.mode = mode;
    }

    public void setTarget(int target)
    {
        this.target = target;
    }

    public void update()
    {
        if (!isOn)
            return;

        if (mode.equals("heat") && current < target)
        {
            current++;
        }
        else if (mode.equals("cool") && current > target)
        {
            current--;
        }
    }

    public String getStatus()
    {
        if (!isOn)
            return "OFF";
        if (current == target)
            return "TARGET REACHED";
        if (mode.equals("heat"))
            return "HEATING";
        return "COOLING";
    }
}
```

**Scoring (9 points):**
- +1 All instance variables declared as `private` with correct types
- +1 Constructor initializes all fields correctly (current=68, isOn=false, mode="heat")
- +1 `turnOn` and `turnOff` correctly toggle the isOn flag
- +1 `setMode` and `setTarget` correctly update their respective fields
- +1 `update` does nothing when system is off
- +1 `update` increments current by 1 in heat mode when current < target
- +1 `update` decrements current by 1 in cool mode when current > target
- +1 `getStatus` returns correct string for all cases
- +1 Uses `.equals()` for String comparison throughout

---

### B2. BankAccount

Design a `BankAccount` class with the following specifications:

- **Instance variables:** account holder name (String), balance (double), and transaction count (int)
- **Constructor:** Takes the name and an initial balance. Transaction count starts at 0. Precondition: initial balance >= 0.
- **`deposit` method:** Takes a double amount, adds it to the balance, increments transaction count. Precondition: amount > 0.
- **`withdraw` method:** Takes a double amount. If the balance is sufficient (>= amount), subtracts the amount, increments transaction count, and returns `true`. Otherwise, does nothing and returns `false`. Precondition: amount > 0.
- **`getBalance` method:** Returns the current balance.
- **`getTransactionCount` method:** Returns the number of transactions.
- **`toString` method:** Returns `"BankAccount[name, balance=$X.XX, transactions=Y]"` with balance formatted to 2 decimal places.

Write the complete `BankAccount` class.

**Solution:**

```java
public class BankAccount
{
    private String name;
    private double balance;
    private int transactions;

    public BankAccount(String name, double initialBalance)
    {
        this.name = name;
        this.balance = initialBalance;
        this.transactions = 0;
    }

    public void deposit(double amount)
    {
        balance += amount;
        transactions++;
    }

    public boolean withdraw(double amount)
    {
        if (balance >= amount)
        {
            balance -= amount;
            transactions++;
            return true;
        }
        return false;
    }

    public double getBalance()
    {
        return balance;
    }

    public int getTransactionCount()
    {
        return transactions;
    }

    public String toString()
    {
        return String.format("BankAccount[%s, balance=$%.2f, transactions=%d]",
                             name, balance, transactions);
    }
}
```

**Scoring (9 points):**
- +1 All instance variables `private`
- +1 Constructor correctly initializes name, balance, and transactions (0)
- +1 `deposit` correctly adds amount and increments transaction count
- +1 `withdraw` checks sufficient balance before withdrawing
- +1 `withdraw` returns true/false correctly and increments count only on success
- +1 `getBalance` returns balance
- +1 `getTransactionCount` returns transactions
- +1 `toString` formats correctly with 2 decimal places on balance
- +1 Class compiles with no errors; correct method signatures

---

### B3. Playlist

Design a `Playlist` class with the following specifications:

- **Instance variables:** name (String), an ArrayList of song titles (ArrayList<String>), and maximum capacity (int)
- **Constructor:** Takes the playlist name and maximum capacity. The song list starts empty.
- **`addSong` method:** Takes a song title (String). If the playlist is not at capacity and the song is not already in the list, adds it and returns `true`. Otherwise returns `false`.
- **`removeSong` method:** Takes a song title. If found, removes it and returns `true`. Otherwise returns `false`.
- **`getSongCount` method:** Returns the number of songs currently in the playlist.
- **`isFull` method:** Returns true if the playlist has reached its maximum capacity.
- **`toString` method:** Returns `"Playlist: Name (X/Y songs)"` where X is current count and Y is capacity.

Write the complete `Playlist` class.

**Solution:**

```java
public class Playlist
{
    private String name;
    private ArrayList<String> songs;
    private int maxCapacity;

    public Playlist(String name, int maxCapacity)
    {
        this.name = name;
        this.songs = new ArrayList<String>();
        this.maxCapacity = maxCapacity;
    }

    public boolean addSong(String title)
    {
        if (songs.size() >= maxCapacity)
            return false;

        for (int i = 0; i < songs.size(); i++)
        {
            if (songs.get(i).equals(title))
                return false;
        }

        songs.add(title);
        return true;
    }

    public boolean removeSong(String title)
    {
        for (int i = 0; i < songs.size(); i++)
        {
            if (songs.get(i).equals(title))
            {
                songs.remove(i);
                return true;
            }
        }
        return false;
    }

    public int getSongCount()
    {
        return songs.size();
    }

    public boolean isFull()
    {
        return songs.size() >= maxCapacity;
    }

    public String toString()
    {
        return "Playlist: " + name + " (" + songs.size() + "/" + maxCapacity + " songs)";
    }
}
```

**Scoring (9 points):**
- +1 All instance variables `private`, correct types including `ArrayList<String>`
- +1 Constructor initializes name, creates empty ArrayList, sets maxCapacity
- +1 `addSong` checks capacity limit
- +1 `addSong` checks for duplicate using `.equals()`
- +1 `addSong` adds song and returns true/false correctly
- +1 `removeSong` searches for and removes the song, returns correct boolean
- +1 `getSongCount` returns songs.size()
- +1 `isFull` returns correct boolean
- +1 `toString` returns correctly formatted string

---

---

## Part C: ArrayList Data Analysis (3 Extra Questions)

---

### C1. Weather Station

```java
public class WeatherStation
{
    private ArrayList<Double> temperatures;

    public WeatherStation(ArrayList<Double> data)
    {
        temperatures = data;
    }

    /** Returns the number of days where the temperature increased
     *  compared to the previous day.
     *  For example, if temperatures is [68.0, 72.5, 70.0, 74.0, 74.0],
     *  the method returns 2 (day 1→2 increased, day 3→4 increased).
     */
    public int countWarmingDays()
    { /* to be implemented in part (a) */ }

    /** Removes all temperatures that are more than 2 standard deviations
     *  away from the mean (outliers). Returns the number removed.
     *  Use the given mean and standard deviation values.
     *  A temperature t is an outlier if |t - mean| > 2 * stdDev
     */
    public int removeOutliers(double mean, double stdDev)
    { /* to be implemented in part (b) */ }

    /** Returns an ArrayList of 7-element ArrayLists, where each inner
     *  list contains a week of temperatures. If the last week is
     *  incomplete (fewer than 7 days), it is still included.
     *  For example, 10 days of data → returns two lists:
     *  first has 7 elements, second has 3 elements.
     */
    public ArrayList<ArrayList<Double>> splitIntoWeeks()
    { /* to be implemented in part (c) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (a)
public int countWarmingDays()
{
    int count = 0;
    for (int i = 1; i < temperatures.size(); i++)
    {
        if (temperatures.get(i) > temperatures.get(i - 1))
        {
            count++;
        }
    }
    return count;
}

// Part (b)
public int removeOutliers(double mean, double stdDev)
{
    int removed = 0;
    for (int i = temperatures.size() - 1; i >= 0; i--)
    {
        if (Math.abs(temperatures.get(i) - mean) > 2 * stdDev)
        {
            temperatures.remove(i);
            removed++;
        }
    }
    return removed;
}

// Part (c)
public ArrayList<ArrayList<Double>> splitIntoWeeks()
{
    ArrayList<ArrayList<Double>> weeks = new ArrayList<ArrayList<Double>>();
    ArrayList<Double> currentWeek = new ArrayList<Double>();

    for (int i = 0; i < temperatures.size(); i++)
    {
        currentWeek.add(temperatures.get(i));
        if (currentWeek.size() == 7)
        {
            weeks.add(currentWeek);
            currentWeek = new ArrayList<Double>();
        }
    }

    if (currentWeek.size() > 0)
    {
        weeks.add(currentWeek);
    }

    return weeks;
}
```

**Scoring (9 points):**
- +1 `countWarmingDays` iterates from index 1, compares consecutive elements
- +1 `countWarmingDays` correctly counts and returns warming days
- +1 `removeOutliers` traverses backward to safely remove
- +1 `removeOutliers` correctly checks |t - mean| > 2 * stdDev
- +1 `removeOutliers` removes outliers and returns correct count
- +1 `splitIntoWeeks` creates outer ArrayList
- +1 `splitIntoWeeks` groups elements into lists of 7
- +1 `splitIntoWeeks` includes the final incomplete week
- +1 Returns correct nested ArrayList structure

---

### C2. Inventory Manager

```java
public class InventoryManager
{
    private ArrayList<String> items;
    private ArrayList<Integer> quantities;

    /** items.get(i) corresponds to quantities.get(i).
     *  Precondition: items.size() == quantities.size() > 0
     */
    public InventoryManager(ArrayList<String> items, ArrayList<Integer> quantities)
    {
        this.items = items;
        this.quantities = quantities;
    }

    /** Returns the name of the item with the highest quantity.
     *  If there is a tie, returns the one that appears first.
     */
    public String getMostStocked()
    { /* to be implemented in part (a) */ }

    /** Removes all items with quantity 0 from both lists.
     *  Maintains the correspondence between the two lists.
     */
    public void removeOutOfStock()
    { /* to be implemented in part (b) */ }

    /** Merges duplicate item names by summing their quantities.
     *  Keeps the first occurrence and removes subsequent duplicates.
     *
     *  For example:
     *  items:      ["apple", "banana", "apple", "cherry", "banana"]
     *  quantities: [10, 5, 8, 3, 2]
     *  After merge:
     *  items:      ["apple", "banana", "cherry"]
     *  quantities: [18, 7, 3]
     */
    public void mergeDuplicates()
    { /* to be implemented in part (c) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (a)
public String getMostStocked()
{
    int maxIndex = 0;
    for (int i = 1; i < quantities.size(); i++)
    {
        if (quantities.get(i) > quantities.get(maxIndex))
        {
            maxIndex = i;
        }
    }
    return items.get(maxIndex);
}

// Part (b)
public void removeOutOfStock()
{
    for (int i = items.size() - 1; i >= 0; i--)
    {
        if (quantities.get(i) == 0)
        {
            items.remove(i);
            quantities.remove(i);
        }
    }
}

// Part (c)
public void mergeDuplicates()
{
    for (int i = 0; i < items.size(); i++)
    {
        for (int j = items.size() - 1; j > i; j--)
        {
            if (items.get(j).equals(items.get(i)))
            {
                quantities.set(i, quantities.get(i) + quantities.get(j));
                items.remove(j);
                quantities.remove(j);
            }
        }
    }
}
```

**Scoring (9 points):**
- +1 `getMostStocked` correctly finds the index of the max quantity
- +1 `getMostStocked` returns the corresponding item name
- +1 `removeOutOfStock` traverses backward
- +1 `removeOutOfStock` removes from both lists in sync
- +1 `removeOutOfStock` correctly identifies quantity == 0
- +1 `mergeDuplicates` compares each item with all subsequent items using `.equals()`
- +1 `mergeDuplicates` sums quantities of duplicates into the first occurrence
- +1 `mergeDuplicates` removes the duplicate entries from both lists
- +1 Maintains correct correspondence between parallel lists throughout

---

### C3. Text Analyzer

```java
public class TextAnalyzer
{
    private ArrayList<String> words;

    public TextAnalyzer(ArrayList<String> words)
    {
        this.words = words;
    }

    /** Returns the longest word in the list.
     *  If there is a tie, returns the one that appears first.
     *  Precondition: words.size() > 0
     */
    public String getLongest()
    { /* to be implemented in part (a) */ }

    /** Returns an ArrayList of unique words (no duplicates),
     *  preserving the order of first appearance.
     *  Comparison is case-sensitive.
     *
     *  For example, if words is ["the", "cat", "and", "the", "dog"],
     *  returns ["the", "cat", "and", "dog"].
     */
    public ArrayList<String> getUniqueWords()
    { /* to be implemented in part (b) */ }

    /** Replaces every occurrence of oldWord with newWord.
     *  Returns the number of replacements made.
     *  Comparison is case-sensitive.
     */
    public int replaceAll(String oldWord, String newWord)
    { /* to be implemented in part (c) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (a)
public String getLongest()
{
    String longest = words.get(0);
    for (int i = 1; i < words.size(); i++)
    {
        if (words.get(i).length() > longest.length())
        {
            longest = words.get(i);
        }
    }
    return longest;
}

// Part (b)
public ArrayList<String> getUniqueWords()
{
    ArrayList<String> unique = new ArrayList<String>();
    for (String w : words)
    {
        boolean found = false;
        for (int i = 0; i < unique.size(); i++)
        {
            if (unique.get(i).equals(w))
            {
                found = true;
            }
        }
        if (!found)
        {
            unique.add(w);
        }
    }
    return unique;
}

// Part (c)
public int replaceAll(String oldWord, String newWord)
{
    int count = 0;
    for (int i = 0; i < words.size(); i++)
    {
        if (words.get(i).equals(oldWord))
        {
            words.set(i, newWord);
            count++;
        }
    }
    return count;
}
```

**Scoring (9 points):**
- +1 `getLongest` compares lengths using `.length()`
- +1 `getLongest` returns first occurrence in case of tie (uses `>` not `>=`)
- +1 `getUniqueWords` creates a new ArrayList
- +1 `getUniqueWords` checks for duplicates using `.equals()` before adding
- +1 `getUniqueWords` preserves order of first appearance
- +1 `getUniqueWords` returns the correct list
- +1 `replaceAll` iterates with index-based loop
- +1 `replaceAll` uses `.equals()` and `.set()` correctly
- +1 `replaceAll` returns the correct count

---

---

## Part D: 2D Array (3 Extra Questions)

---

### D1. Tic-Tac-Toe Board

A tic-tac-toe board is represented as a 3x3 2D array of Strings, where each cell is "X", "O", or " " (empty).

```java
public class TicTacToe
{
    private String[][] board; // 3x3

    public TicTacToe(String[][] board)
    {
        this.board = board;
    }

    /** Returns true if the given player ("X" or "O") has won
     *  by completing any row, column, or diagonal.
     */
    public boolean hasWon(String player)
    { /* to be implemented in part (a) */ }

    /** Returns the number of empty cells on the board. */
    public int countEmpty()
    { /* to be implemented in part (b) */ }
}
```

Write both methods.

**Solution:**

```java
// Part (a)
public boolean hasWon(String player)
{
    // Check rows
    for (int r = 0; r < 3; r++)
    {
        if (board[r][0].equals(player) && board[r][1].equals(player)
            && board[r][2].equals(player))
            return true;
    }

    // Check columns
    for (int c = 0; c < 3; c++)
    {
        if (board[0][c].equals(player) && board[1][c].equals(player)
            && board[2][c].equals(player))
            return true;
    }

    // Check diagonals
    if (board[0][0].equals(player) && board[1][1].equals(player)
        && board[2][2].equals(player))
        return true;

    if (board[0][2].equals(player) && board[1][1].equals(player)
        && board[2][0].equals(player))
        return true;

    return false;
}

// Part (b)
public int countEmpty()
{
    int count = 0;
    for (int r = 0; r < board.length; r++)
    {
        for (int c = 0; c < board[r].length; c++)
        {
            if (board[r][c].equals(" "))
                count++;
        }
    }
    return count;
}
```

**Scoring (9 points):**
- +1 `hasWon` checks all 3 rows
- +1 `hasWon` checks all 3 columns
- +1 `hasWon` checks both diagonals
- +1 `hasWon` uses `.equals()` for String comparison
- +1 `hasWon` returns true/false correctly
- +1 `countEmpty` traverses entire 2D array
- +1 `countEmpty` correctly identifies empty cells using `.equals(" ")`
- +1 `countEmpty` returns correct count
- +1 No array index errors; correct boundary handling

---

### D2. Spreadsheet

A spreadsheet stores integer values in a 2D grid.

```java
public class Spreadsheet
{
    private int[][] data;

    public Spreadsheet(int[][] data)
    {
        this.data = data;
    }

    /** Returns a 1D array where each element is the sum
     *  of the corresponding column.
     *  The length of the returned array equals the number of columns.
     */
    public int[] columnSums()
    { /* to be implemented in part (a) */ }

    /** Returns true if the grid contains any row where all
     *  elements are the same value, false otherwise.
     */
    public boolean hasUniformRow()
    { /* to be implemented in part (b) */ }

    /** Transposes the data: rows become columns and columns become rows.
     *  Returns a new 2D array with dimensions swapped.
     *  The original data is NOT modified.
     *
     *  For example:
     *  {{1, 2, 3},     becomes   {{1, 4},
     *   {4, 5, 6}}                {2, 5},
     *                              {3, 6}}
     */
    public int[][] transpose()
    { /* to be implemented in part (c) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (a)
public int[] columnSums()
{
    int cols = data[0].length;
    int[] sums = new int[cols];
    for (int c = 0; c < cols; c++)
    {
        for (int r = 0; r < data.length; r++)
        {
            sums[c] += data[r][c];
        }
    }
    return sums;
}

// Part (b)
public boolean hasUniformRow()
{
    for (int r = 0; r < data.length; r++)
    {
        boolean uniform = true;
        for (int c = 1; c < data[r].length; c++)
        {
            if (data[r][c] != data[r][0])
            {
                uniform = false;
            }
        }
        if (uniform)
            return true;
    }
    return false;
}

// Part (c)
public int[][] transpose()
{
    int rows = data.length;
    int cols = data[0].length;
    int[][] result = new int[cols][rows];
    for (int r = 0; r < rows; r++)
    {
        for (int c = 0; c < cols; c++)
        {
            result[c][r] = data[r][c];
        }
    }
    return result;
}
```

**Scoring (9 points):**
- +1 `columnSums` creates array of correct size (number of columns)
- +1 `columnSums` uses column-major traversal
- +1 `columnSums` correctly sums and returns
- +1 `hasUniformRow` checks each row
- +1 `hasUniformRow` compares all elements in a row to the first element
- +1 `hasUniformRow` returns true immediately upon finding a uniform row
- +1 `transpose` creates new array with swapped dimensions [cols][rows]
- +1 `transpose` correctly maps data[r][c] to result[c][r]
- +1 `transpose` returns new array; original unchanged

---

### D3. Grid Pathfinder

A grid contains integer values. You need to analyze paths through the grid.

```java
public class GridAnalyzer
{
    private int[][] grid;

    public GridAnalyzer(int[][] grid)
    {
        this.grid = grid;
    }

    /** Returns the sum of all elements on the main diagonal
     *  (top-left to bottom-right).
     *  Only considers positions where row index == column index.
     *  Works for non-square grids (stops at the shorter dimension).
     */
    public int diagonalSum()
    { /* to be implemented in part (a) */ }

    /** Returns true if there exists any 2x2 sub-grid where all
     *  four values are equal, false otherwise.
     *  Precondition: grid has at least 2 rows and 2 columns.
     */
    public boolean has2x2Block()
    { /* to be implemented in part (b) */ }

    /** Rotates the grid 90 degrees clockwise and returns the result
     *  as a new 2D array. The original grid is NOT modified.
     *
     *  For a grid with R rows and C columns, the result has C rows
     *  and R columns. Element at [r][c] moves to [c][R-1-r].
     *
     *  For example:
     *  {{1, 2, 3},     becomes   {{7, 4, 1},
     *   {4, 5, 6},                {8, 5, 2},
     *   {7, 8, 9}}                {9, 6, 3}}
     */
    public int[][] rotateClockwise()
    { /* to be implemented in part (c) */ }
}
```

Write all three methods.

**Solution:**

```java
// Part (a)
public int diagonalSum()
{
    int sum = 0;
    int limit = Math.min(grid.length, grid[0].length);
    for (int i = 0; i < limit; i++)
    {
        sum += grid[i][i];
    }
    return sum;
}

// Part (b)
public boolean has2x2Block()
{
    for (int r = 0; r < grid.length - 1; r++)
    {
        for (int c = 0; c < grid[r].length - 1; c++)
        {
            int val = grid[r][c];
            if (grid[r][c+1] == val && grid[r+1][c] == val
                && grid[r+1][c+1] == val)
            {
                return true;
            }
        }
    }
    return false;
}

// Part (c)
public int[][] rotateClockwise()
{
    int rows = grid.length;
    int cols = grid[0].length;
    int[][] result = new int[cols][rows];
    for (int r = 0; r < rows; r++)
    {
        for (int c = 0; c < cols; c++)
        {
            result[c][rows - 1 - r] = grid[r][c];
        }
    }
    return result;
}
```

**Scoring (9 points):**
- +1 `diagonalSum` uses `Math.min` for non-square grids
- +1 `diagonalSum` accesses grid[i][i] and returns correct sum
- +1 `has2x2Block` iterates with correct bounds (length - 1)
- +1 `has2x2Block` checks all four positions of the 2x2 sub-grid
- +1 `has2x2Block` returns true when found, false otherwise
- +1 `rotateClockwise` creates new array with dimensions [cols][rows]
- +1 `rotateClockwise` correctly maps grid[r][c] to result[c][rows-1-r]
- +1 `rotateClockwise` works for non-square grids
- +1 Returns new array; original grid unchanged
